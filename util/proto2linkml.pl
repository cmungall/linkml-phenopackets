#!/usr/bin/perl -w
use YAML::Syck;
use Getopt::Long;
use strict;

# Usage: proto2linkml.pl [--source URL] FILE.proto > FILE.yaml
#
#   --source   URL of the .proto file that was converted, which becomes the
#              `source` of the schema. Only used for the root module.
#
# This is not a general protobuf parser. It handles the constructs that are used
# in phenopacket-schema, one statement per line, and stops at anything else.
my $schema_source;
GetOptions("source=s" => \$schema_source)
    or die "Usage: $0 [--source URL] FILE.proto\n";

my $id = $ARGV[0];
$id =~ s@.*/@@;
$id =~ s@\.proto@@;
my $url = "https://w3id.org/linkml/phenopackets/$id";

our @INLINED = qw(Abundance
Cohort
CytobandInterval
Disease
DoseInterval
Expression
Extension
ExternalReference
Family
Feature
File
GeneDescriptor
GenomicInterpretation
HaplotypeMember
MedicalAction
MetaData
MolecularVariation
OntologyClass
Person
Phenopacket
PhenotypicFeature
Resource
SequenceExpression
SequenceState
SimpleInterval
SystemicVariation
TimeElement
TimeInterval
TypedQuantity
Update
UtilityVariation
VariationSetMember
Biosample
Individual
Interpretation
    Measurement);

our %INLINED_H = map { ($_ => 1) }  @INLINED;

# A protobuf `map<string, string>` field is shorthand for a repeated entry message
# with a `key` (field 1) and a `value` (field 2). It is translated to a multivalued
# attribute that is inlined as a dictionary of entries of this class. LinkML accepts
# such a dictionary in the compact {key: value} form that protobuf uses in JSON.
my $MAP_ENTRY_CLASS = 'DictionaryEntry';

my $schema = {
    id => "$url",
    name => $id,
    default_prefix => $id,
    description => "Automatic translation of phenopackets protobuf to LinkML.",
    prefixes =>
    {
        'linkml' => 'https://w3id.org/linkml/',
            'ARGO' => 'https://docs.icgc-argo.org/dictionary/',
            'FHIR' => 'http://hl7.org/fhir/',
            $id => "$url/",
            'MONDO' => 'http://purl.obolibrary.org/obo/MONDO_',
            'UBERON' => 'http://purl.obolibrary.org/obo/UBERON_',
            'NCIT' => 'http://purl.obolibrary.org/obo/NCIT_',
            'GENO' => 'http://purl.obolibrary.org/obo/GENO_',
            'HP' => 'http://purl.obolibrary.org/obo/HP_',
            'UO' => 'http://purl.obolibrary.org/obo/UO_',
            'LOINC' => 'https://loinc.org/',
            'UCUM' => 'http://unitsofmeasure.org/',
    },
    imports => ['linkml:types'],
    classes => {},
    slots => {},
    enums => {},
    #types => {
    #    'IdentifierString'=>{
    #        'typeof'=>'string',
    #            'annotations'=>{'percent_encoded'=>'true'}
    #        },
    #},
};
$schema->{source} = $schema_source if defined $schema_source;

if ($id eq 'base') {
    $schema->{classes}->{$MAP_ENTRY_CLASS} = {
        description => "An entry of a protobuf map<string, string> field. An attribute that holds a map is multivalued and inlined as a dictionary of its entries, which can be written as {key: value, ...}",
        attributes => {
            key => {
                range => 'string',
                key => 'true',
                description => 'The key of the map entry. Keys are unique within a map.',
                annotations => {rank => 1},
            },
            value => {
                range => 'string',
                description => 'The value of the map entry.',
                annotations => {rank => 2},
            },
        },
    };
}
if ($id eq 'phenopackets') {
    push(@{$schema->{imports}}, "cv_terms")
}

my %RMAP = (
    'bool' => 'boolean',
    'uint32' => 'integer',
    'uint64' => 'integer',
    'bytes' => 'string',
    'int32' => 'integer',
    'int64' => 'integer',
    'Timestamp' => 'string',   # https://github.com/linkml/linkml/issues/629
    );

my $MESSAGE = qr@^\s*message\s+(\w+)\s*\{\s*$@;
my $ENUM = qr@^\s*enum\s+(\w+)\s*\{\s*$@;
my $ONEOF = qr@^\s*oneof\s+(\w+)\s*\{\s*$@;
my $CLOSE = qr@^\s*\}\s*;?\s*$@;

my @lines = <>;
foreach (@lines) {
    s@\r?\n$@@;
}

# Pre-scan the declarations. A nested message is normally given its simple name
# (Pedigree.Person => Person). When the same simple name is declared more than
# once in the file (Haplotype.Member and VariationSet.Member in VRS) the names of
# the enclosing messages are prepended (HaplotypeMember, VariationSetMember), so
# that no two messages of the file are translated to the same class.
my %msg_count = ();   # simple message name => number of declarations in this file
my %enum_count = ();  # simple enum name => number of declarations in this file
my %scoped = ();      # "Enclosing.Messages" => { simple name => class name }
{
    foreach (@lines) {
        my ($code) = split_comment($_);
        if ($code =~ m@^\s*(?:message|enum|oneof)\b.*\{.*\}@) {
            die "$id.proto: a block that is opened and closed on one line is not supported: $_\n";
        }
        $msg_count{$1}++ if $code =~ $MESSAGE;
        if ($code =~ $ENUM && ++$enum_count{$1} > 1) {
            die "$id.proto: more than one enum is called $1, which is not supported\n";
        }
    }
    my @scan = ();    # '' for enum/oneof blocks, otherwise the message name
    foreach (@lines) {
        my ($code) = split_comment($_);
        if ($code =~ $MESSAGE) {
            my $proto_name = $1;
            my @parents = grep { $_ ne '' } @scan;
            $scoped{join('.', @parents)}->{$proto_name} = class_name($proto_name, @parents);
            push(@scan, $proto_name);
        }
        elsif ($code =~ $ENUM || $code =~ $ONEOF) {
            push(@scan, '');
        }
        elsif ($code =~ $CLOSE) {
            pop(@scan);
        }
    }
}

# Comments are attributed to elements following the rules of protoc:
#  - a comment directly above an element is its description (leading comment)
#  - a comment on the same line as an element, or else one directly below it that
#    is followed by a blank line or by the end of the block, belongs to that
#    element (trailing comment)
#  - other comment blocks, separated by blank lines on both sides, are kept as
#    comments of the next element (detached comments)
# The lines of a comment are kept apart, separated by newlines, until the whole
# file has been read: the keywords of phenopacket-schema are written on lines of
# their own, see split_documentation.
my $desc = "";
my @detached = ();     # comment blocks separated from the next element by a blank line
my $prev;              # the element declared on the previous line, if any
my @documented = ();   # the elements that are declared in the file, with what is known about them
my $c = {};
my $e = {};
my @stack = ();
my @cstack = ();       # enclosing [class, class name] pairs of the current message
my @mstack = ();       # protobuf names of the current message and its enclosing messages
my @oneofs = ();
my $oneof = {};
my %pv_order = ();     # enum name => permissible values in declaration order
my $current_enum;
my $pack;
my $current_class;
foreach (@lines) {
    if (m@^\s*$@) {
        if ($desc ne '') {
            if ($prev) {
                add_trailing_comment($prev, $desc);
            }
            else {
                push(@detached, $desc);
            }
            $desc = '';
        }
        $prev = undef;
        next;
    }
    if (m@^\s*//\s*(.*)@) {
        if ($desc ne '') {
            $desc .= "\n$1";
        }
        else {
            $desc = "$1";
        }
        next;
    }
    my $top;
    if (@stack) {
        $top = $stack[-1];
    }
    else {
        $top = '';
    }
    # $new is the element that this line declares, if any
    my $new;
    my ($code, $trailing) = split_comment($_);
    if ($code =~ m@^\s*import\s+(?:public\s+|weak\s+)?"(?:.*/)?(\w+)\.proto"\s*;\s*$@) {
        push(@{$schema->{imports}}, $1);
    }
    elsif ($code =~ $MESSAGE) {
        my $proto_name = $1;
        my $name = class_name($proto_name, @mstack);
        $desc = fix_desc($desc);
        push(@cstack, [$c, $current_class]);
        push(@mstack, $proto_name);
        $c = {description=>$desc, attributes=>{}};
        $c->{comments} = [@detached] if @detached;
        push(@documented, {element=>$c, kind=>'class', name=>$name, detached=>scalar(@detached)});
        $schema->{classes}->{$name} = $c;
        $current_class = $name;
        if ($name eq 'Phenopacket') {
            $schema->{classes}->{'Phenopacket'}->{'tree_root'} = 'true';
        }
        $new = $c;
        push(@stack, 'c');
    }
    elsif ($code =~ $ENUM) {
        $current_enum = $1;
        $e = {description=>$desc, permissible_values=>{}};
        $e->{comments} = [@detached] if @detached;
        push(@documented, {element=>$e, kind=>'enum', name=>$current_enum, detached=>scalar(@detached)});
        $schema->{enums}->{$current_enum} = $e;
        $pv_order{$current_enum} = [];
        $new = $e;
        push(@stack, 'e');
    }
    elsif ($code =~ $ONEOF) {
        my $oneof_name = $1;
        $oneof = {name=>$oneof_name, description=>$desc, comments=>[@detached], detached=>scalar(@detached)};
        $new = $oneof;
        push(@stack, 'oneof');
    }
    elsif ($top eq 'e' && $code =~ m@^\s*(\w+)\s*=\s*(-?\d+)\s*(\[[^\]]*\])?\s*;\s*$@) {
        my ($value, $number, $opts) = ($1, $2, $3);
        # the number of an enum value is recorded in the same way as a field number
        my $pv = {description=>$desc, annotations=>{rank=>$number}};
        $pv->{comments} = [@detached] if @detached;
        push(@documented, {element=>$pv, kind=>'value', name=>$value, detached=>scalar(@detached)});
        $pv->{deprecated} = deprecation() if is_deprecated($opts);
        $e->{permissible_values}->{$value} = $pv;
        push(@{$pv_order{$current_enum}}, $value);
        $new = $pv;
    }
    elsif (($top eq 'c' || $top eq 'oneof') && $code =~ m@^\s*(\S.*?)\s+(\w+)\s*=\s*(\d+)\s*(\[[^\]]*\])?\s*;\s*$@) {
        my ($range, $n, $ord, $opts) = ($1,$2,$3,$4);
        my $mv = 0;
        if ($range =~ s@^repeated\s+@@) {
            $mv = 1;
        }
        $range =~ s@^optional\s+@@;
        # Attributes are named after the protobuf JSON name of the field, which is
        # what a phenopacket in JSON/YAML uses (individual_id => individualId). The
        # VRS `_id` fields have the JSON name `Id`.
        if ($opts && $opts =~ m@\bjson_name\s*=\s*"([^"]+)"@) {
            $n = $1;
        }
        else {
            $n = json_name($n);
        }
        my $is_map = 0;
        if ($range =~ m@^map\s*<\s*string\s*,\s*string\s*>$@) {
            if ($id ne 'base' && !grep { $_ eq 'base' } @{$schema->{imports}}) {
                die "$id.proto: $current_class.$n is a map, but $id does not import base, which defines $MAP_ENTRY_CLASS\n";
            }
            $range = $MAP_ENTRY_CLASS;
            $mv = 1;
            $is_map = 1;
        }
        elsif ($range =~ m@^map\b@) {
            die "$id.proto: unsupported map type for $current_class.$n: $range\n";
        }
        else {
            ## google.protobuf.Timestamp -> Timestamp
            $range = resolve_range($range, @mstack);
        }
        if ($RMAP{$range}) {
            $range = $RMAP{$range}
        }
        if ($range eq 'Any') {
            $range = "string";
        }
        my $attribute = {range=>$range, description=>$desc, annotations=>{rank=>$ord}};
        $attribute->{comments} = [@detached] if @detached;
        push(@documented, {element=>$attribute, kind=>'attribute', name=>$n, detached=>scalar(@detached), class=>$current_class});
        # a field that has a comment behind it cannot get another one below it
        $new = $attribute if $trailing eq '';
        if ($trailing ne '') {
            # the comment behind a field documents it when there is none above it
            add_trailing_comment($attribute, $trailing);
            $trailing = '';
        }
        $c->{attributes}->{$n} = $attribute;
        if ($mv) {
            $c->{attributes}->{$n}->{multivalued} = 'true';
        }
        if (is_deprecated($opts)) {
            $c->{attributes}->{$n}->{deprecated} = deprecation();
        }
        if ($n eq 'id') {
            #$c->{attributes}->{$n}->{range} = 'IdentifierString';
            $c->{attributes}->{$n}->{range} = 'string';
            if ($current_class ne "OntologyClass") {
                $c->{attributes}->{$n}->{annotations}->{percent_encoded} = 'true';
            }
        }
        if ($top eq 'oneof') {
            push(@oneofs, $n);
        }
        if ($range =~ m@^[A-Z]@) {
            if ($range !~ m@String!@) {
                #$c->{attributes}->{$n}->{inlined} = 'true';
            }
        }
        if ($is_map) {
            # inlined as a dictionary keyed by the entry key (not as a list)
            $c->{attributes}->{$n}->{inlined} = 'true';
        }
        elsif ($INLINED_H{$range}) {
            if ($mv) {
                $c->{attributes}->{$n}->{inlined_as_list} = 'true';
            }
            else {
                $c->{attributes}->{$n}->{inlined} = 'true';
            }
        }
    }
    elsif ($code =~ $CLOSE) {
        my $popped = pop @stack;
        if ($desc ne '' && $prev) {
            add_trailing_comment($prev, $desc);
            $desc = '';
        }
        # Comments left at the end of a block are notes about the element that is
        # being closed, not the description of whatever is declared next
        my @notes = @detached;
        push(@notes, $desc) if $desc ne '';
        if ($popped eq 'oneof') {
            # A message can have several oneofs: each one is translated to its own rule
            my @conds = map { {slot_conditions=>{$_=>{required => 'true'}}} } @oneofs;
            my $rule = {
                annotations => {oneof => $oneof->{name}},
                postconditions => {
                    exactly_one_of => \@conds
                }
            };
            push(@{$oneof->{comments}}, @notes);
            $rule->{description} = $oneof->{description} if $oneof->{description} ne '';
            $rule->{comments} = $oneof->{comments} if @{$oneof->{comments}};
            push(@documented, {element=>$rule, kind=>'rule', name=>$oneof->{name}, detached=>$oneof->{detached}});
            push(@{$c->{rules}}, $rule);
            @oneofs = ();
        }
        elsif ($popped eq 'c') {
            push(@{$c->{comments}}, @notes) if @notes;
            pop(@mstack);
            ($c, $current_class) = @{pop @cstack};
        }
        elsif ($popped eq 'e') {
            push(@{$e->{comments}}, @notes) if @notes;
            $e = {};
        }
    }
    elsif ($code =~ m@^\s*syntax\s*=\s*"(\S+)"\s*;@) {
        die "$id.proto: only proto3 is supported\n" unless $1 eq 'proto3';
    }
    elsif ($code =~ m@^\s*package\s+(\S+)\s*;@) {
        $pack = $1;
    }
    elsif ($code =~ m@^\s*option\s+(\S+)\s*=(.*);@) {
    }
    else {
        die "$id.proto: cannot parse this line: $_\n";
    }
    if ($new && $trailing ne '') {
        # the comment behind the declaration of a message, an enum, a oneof or an
        # enum value; nothing below it can then be a trailing comment as well
        add_trailing_comment($new, $trailing);
        $new = undef;
    }
    # the comments above this line have been used, or do not belong to anything
    $desc = '';
    @detached = ();
    $prev = $new;
}

# In phenopacket-schema a comment is more than a description. It also gives the
# requirement level, mappings, links, examples and other names of an element,
# each in a fixed form and nearly always on a line of its own. LinkML has a slot
# for each of these, and a line that has one of these forms is taken out of the
# description:
#
#   REQUIRED, OPTIONAL            the requirement level. REQUIRED makes an attribute required. Both
#                                 are left out when they are a line of their own or end a line.
#   FHIR mapping: X (URL)         a mapping to FHIR:X, and the link as see_also
#   ARGO mapping a::b             a mapping to ARGO:a.b
#   URL, See URL [and URL]        see_also
#   e.g., For example, Examples:  examples, when what follows are values of the attribute
#   Note ..., *CAUTION* ...       a comment, when it ends the description
#
# The description keeps every other line, so that a comment that does not follow
# these forms is translated as it was. Two things are copied, and stay in the
# description as well: a link within a sentence (see_also), and another name of
# the element, as in "(aka term, concept)" (aliases).
my $URL = qr@(?:https?|file)://[^\s)'"]+@;
my $CURIE = qr@[A-Za-z]\w*:[A-Za-z0-9][\w-]*@;
my $FHIR_PATH = qr@[A-Z]\w*(?:(?:\.|::)\w+)*@;
my $EXAMPLE = qr@(?:[Ee]\.g\.,?|For example|Examples?:)@;

# The comments of google/protobuf/*.proto do not use these keywords: they are kept whole
my $has_keywords = !defined($pack) || $pack ne 'google.protobuf';
foreach my $d (@documented) {
    my $element = $d->{element};
    my $documentation = defined($element->{description}) ? $element->{description} : '';
    my %parts = $has_keywords
        ? split_documentation($documentation, $d->{kind}, $d->{name}, $element->{range})
        : (description => one_line($documentation));
    $element->{description} = delete $parts{description};
    # a rule has a description only when its oneof has one
    delete $element->{description} if $d->{kind} eq 'rule' && $element->{description} eq '';
    # The comments stay in the order of the file: what was taken out of the description
    # follows the comments above the element, and precedes the ones below it
    my @comments = map { one_line($_) } @{$element->{comments} || []};
    splice(@comments, $d->{detached}, 0, @{delete $parts{comments} || []});
    $element->{comments} = \@comments if @comments;
    foreach my $slot (keys %parts) {
        $element->{$slot} = $parts{$slot} if @{$parts{$slot}};
    }
    if ($d->{kind} eq 'attribute') {
        my $required = $documentation =~ m@REQUIRED@;
        $element->{required} = 'true' if $required;
        if ($d->{name} eq 'id') {
            if ($required) {
                $element->{identifier} = 'true';
            }
            else {
                warn "$id.proto: id for $d->{class} not required\n";
            }
        }
    }
}

# YAML::Syck sorts mapping keys, but the order of enum values is meaningful: the
# first value of a proto3 enum is its default. The permissible values are therefore
# emitted one by one, in declaration order, and spliced into the dumped schema.
my %pv_placeholder = ();
foreach my $enum_name (keys %{$schema->{enums}}) {
    my $en = $schema->{enums}->{$enum_name};
    my $placeholder = "PERMISSIBLE_VALUES_OF_$enum_name";
    $pv_placeholder{$placeholder} = [map { [$_, $en->{permissible_values}->{$_}] } @{$pv_order{$enum_name}}];
    $en->{permissible_values} = $placeholder;
}

my $s = Dump($schema);
$s =~ s@^( *)permissible_values: (PERMISSIBLE_VALUES_OF_\w+) *$@dump_permissible_values($1, $pv_placeholder{$2})@gme;
$s =~ s@\-\-\-@@;
# booleans are set as the string 'true' above
$s =~ s@^(\s*(?:identifier|inlined|inlined_as_list|key|multivalued|percent_encoded|required|tree_root): )'true'$@$1true@gm;
# The value of an example is a string. YAML::Syck does not quote a string that
# looks like a number or a timestamp, which a YAML parser then reads as one.
$s =~ s@^(\s+value: )([-+.\d]\S*)$@$1 . single_quoted($2)@gme;
print $s;


sub fix_desc {
    my $desc = shift;
    $desc =~ s@^Protocol Buffers.*POSSIBILITY OF SUCH DAMAGE\.\s+@@s;
    return $desc;
}

# The lines of a comment as one line of text
sub one_line {
    my $comment = shift;
    return join(' ', split(/\n/, $comment, -1));
}

sub trim {
    my $text = shift;
    $text =~ s@^\s+|\s+$@@g;
    return $text;
}

sub unique {
    my %seen = ();
    return grep { !$seen{$_}++ } @_;
}

sub single_quoted {
    my $text = shift;
    $text =~ s@'@''@g;
    return "'$text'";
}

# The links in a text, without the punctuation that follows them
sub links {
    my $text = shift;
    my @links = $text =~ m@($URL)@g;
    s@[.,;:]+$@@ foreach @links;
    return @links;
}

# The CURIE of an element of FHIR: Condition.onset, which is also written Condition::onset
sub fhir_curie {
    my $path = shift;
    $path =~ s@::@.@g;
    return "FHIR:$path";
}

# Split the comment that documents an element into its description and the other
# slots that its keywords stand for (see above). Returns the description and, for
# each of the other slots, the list of its values.
sub split_documentation {
    my ($documentation, $kind, $name, $range) = @_;
    my @lines = split(/\n/, $documentation, -1);
    my @text = ();        # the lines that remain the description
    my @comments = ();
    my @see_also = ();
    my @examples = ();
    my @mappings = ();    # [vocabulary, CURIE, whether the comment qualifies the mapping]
    my $after_fhir = 0;   # the previous line is a FHIR mapping
    my $in_example = 0;   # an example has started that is not a list of values
    for (my $i = 0; $i < @lines; $i++) {
        my $kept = $lines[$i];
        my $line = trim($kept);
        my $continues_fhir = $after_fhir;
        $after_fhir = 0;
        if ($line eq '') {
            # an empty line ends a paragraph
            $in_example = 0;
            push(@text, $kept);
            next;
        }
        # the requirement level
        next if $line =~ m@^(?:REQUIRED|OPTIONAL)[.!]?$@;
        $kept = $line if $line =~ s@\s+(?:REQUIRED|OPTIONAL)[.!]?$@@;
        # mappings
        if ($line =~ m@^FHIR mapping:?\s+(.+?)\.?$@) {
            # FHIR mapping: Condition (URL) or Observation (URL)
            my @targets = map { [m@^($FHIR_PATH)(?:\s+\(($URL)\))?$@] } split(/\s+or\s+/, $1);
            if (!grep { !@$_ } @targets) {
                foreach my $target (@targets) {
                    push(@mappings, ['FHIR', fhir_curie($target->[0]), @targets > 1]);
                    push(@see_also, $target->[1]) if defined $target->[1];
                }
                $after_fhir = 1;
                next;
            }
        }
        if ($continues_fhir && $line =~ m@^see also\s+($FHIR_PATH)(?:\s+\(($URL)\))?$@) {
            my ($path, $link) = ($1, $2);
            push(@mappings, ['FHIR', fhir_curie($path), 1]);
            push(@see_also, $link) if defined $link;
            $after_fhir = 1;
            next;
        }
        if ($line =~ m@^ARGO(?: mapping)?:?\s+(\w+)::(\w+)\s*(.*)$@) {
            my ($entity, $field, $remark) = ($1, $2, $3);
            # "(missing)" says that phenopacket-schema has no such field
            push(@mappings, ['ARGO', "ARGO:$entity.$field", $remark ne '']) if $remark ne '(missing)';
            push(@comments, $line) if $remark ne '';
            next;
        }
        if ($line =~ m@^(?:(?:FHIR|ARGO) mapping\b|[A-Z][A-Z0-9-]+ mapping:)@) {
            # a mapping that cannot be written as a CURIE, as in: PDX-MI mapping: 'Specimen tumor tissue'
            push(@comments, $line);
            next;
        }
        # links
        if ($line =~ m@^(?:[Ss]ee\s+)?$URL(?:\s+and\s+$URL)*$@) {
            push(@see_also, links($line));
            next;
        }
        # examples
        my ($head, $list);
        if ($line =~ m@^$EXAMPLE\s*(.*)$@) {
            ($head, $list) = ('', $1);
        }
        elsif ($line =~ m@^(.*\S)\s+$EXAMPLE\s*(.*)$@) {
            ($head, $list) = ($1, $2);
        }
        if (defined $list) {
            if ($kind eq 'attribute') {
                # The list goes on to the next line when it has not started yet or
                # ends with "or", and for as long as a line starts with: or "..."
                my $next = $i + 1;
                while (($list eq '' || $list =~ m@\sor$@) && $next < @lines) {
                    $list = trim("$list $lines[$next++]");
                }
                while ($next < @lines && $lines[$next] =~ m@^\s*or\s+"@) {
                    $list .= ' ' . trim($lines[$next++]);
                }
                my ($stop, $note, @values) = example_values($list, $range);
                if (@values) {
                    push(@examples, @values);
                    push(@comments, $note) if defined $note;
                    # what precedes the list ends where the list ended
                    $head =~ s@,$@@;
                    $head .= $stop if $head ne '' && $head !~ m@[.!?]$@;
                    push(@text, $head) if $head ne '';
                    $i = $next - 1;
                    next;
                }
            }
            # an example in words: the links in it are not references
            push(@see_also, links($head)) if !$in_example;
            $in_example = 1;
        }
        elsif (!$in_example) {
            push(@see_also, links($line));
        }
        push(@text, $kept);
    }
    my $description = trim(join(' ', @text));
    # a remark that ends the description
    if ($description =~ m@^(.*?[.!?])\s+((?:Note\b|\*CAUTION\*).*)$@s) {
        $description = $1;
        push(@comments, $2);
    }
    # Other names of the element, which the first sentence gives: "A class (aka term,
    # concept)", "class label, aka name" or, for Individual, "An individual (or subject)"
    my @aliases = ();
    my ($sentence) = split(/\. /, $description);
    if (defined $sentence) {
        push(@aliases, split(/,\s*/, $1)) if $sentence =~ m@\(aka ([^()]+)\)@;
        push(@aliases, $1) if $sentence =~ m@,\s+aka (\w+)@;
        push(@aliases, $1) if $sentence =~ m@\b\Q$name\E \(or (\w+)\)@i;
    }
    # The only mapping to a vocabulary is an exact mapping. When the comment gives
    # more than one, each of them covers a part of the element (narrow mappings).
    # A mapping that the comment qualifies, with "or", "see also" or a remark, is
    # a related mapping.
    my %unqualified = ();
    $unqualified{$_->[0]}++ foreach grep { !$_->[2] } @mappings;
    my %by_predicate = ();
    foreach my $mapping (@mappings) {
        my ($vocabulary, $curie, $qualified) = @$mapping;
        my $predicate = $qualified ? 'related_mappings'
            : $unqualified{$vocabulary} == 1 ? 'exact_mappings'
            : 'narrow_mappings';
        push(@{$by_predicate{$predicate}}, $curie);
    }
    return (
        description => $description,
        comments => \@comments,
        see_also => [unique(@see_also)],
        examples => \@examples,
        aliases => \@aliases,
        map { ($_ => [unique(@{$by_predicate{$_}})]) } keys %by_predicate,
    );
}

# The examples that a list of values gives for an attribute with this range: the
# full stop that ends the list, a note about the list, and an example for each
# value. Nothing is returned unless every item of the list is such a value, so
# that an example that is written in words stays in the description.
sub example_values {
    my ($list, $range) = @_;
    my $note;
    $note = $1 if $list =~ s@\s*\((note [^()]*)\)$@@;
    my $stop = $list =~ s@(?<!\.)\.$@@ ? '.' : '';
    # a bracket that was never opened
    $list =~ s@\)$@@ if ($list =~ tr/)//) > ($list =~ tr/(//);
    my @values = ();
    if ($range eq 'OntologyClass') {
        # An ontology class is given by its CURIE, with or without its label:
        # HP:0001363, HP:0001363 (Craniosynostosis), "Craniosynostosis" (HP:0001363)
        # or "HP:0001363" "Craniosynostosis"
        my @terms = ();
        if ($list =~ m@^"($CURIE)"\s+"([^"]+)"$@) {
            @terms = ([$1, $2]);
        }
        else {
            foreach my $item (split(/,\s+|\s+or\s+/, $list)) {
                if ($item =~ m@^($CURIE)(?:\s+\(([^()]+)\))?$@) {
                    push(@terms, [$1, $2]);
                }
                elsif ($item =~ m@^"([^"]+)"\s+\(($CURIE)\)$@) {
                    push(@terms, [$2, $1]);
                }
                else {
                    return;
                }
            }
        }
        foreach my $term (@terms) {
            my ($curie, $label) = @$term;
            # `value` is what the documentation shows, `object` is the example itself
            my $example = {value=>$curie, object=>{id=>$curie}};
            if (defined $label) {
                $example->{description} = $label;
                $example->{object}->{label} = $label;
            }
            push(@values, $example);
        }
    }
    elsif ($range eq 'string') {
        # A string is given in quotes, with or without what it stands for
        # ("2018-03-01T00:00:00Z" for ...), or as a URL, a CURIE, a timestamp or a word
        foreach my $item (split(/,\s+|\s+or\s+/, $list)) {
            if ($item =~ m@^"([^"]+)"(?:\s+for\s+(.+))?$@) {
                push(@values, defined $2 ? {value=>$1, description=>$2} : {value=>$1});
            }
            elsif ($item =~ m@^(?:$URL|$CURIE|\d{4}-\d\d-\d\dT[\d:.]+Z|[\w+-]+)$@) {
                push(@values, {value=>$item});
            }
            else {
                return;
            }
        }
    }
    return unless @values;
    return ($stop, $note, @values);
}

# The statement on a line and the text of the // comment behind it. Statements
# that contain // themselves, in a string, are not supported.
sub split_comment {
    my $line = shift;
    if ($line =~ m@^(.*?)\s*//\s*(.*?)\s*$@) {
        return ($1, $2);
    }
    return ($line, '');
}

# A trailing comment documents an element that has no description of its own,
# and is an additional comment otherwise
sub add_trailing_comment {
    my ($element, $comment) = @_;
    if (!defined($element->{description}) || $element->{description} eq '') {
        $element->{description} = $comment;
    }
    else {
        push(@{$element->{comments}}, $comment);
    }
}

# Whether the options of a field or of an enum value, [...], mark it as deprecated
sub is_deprecated {
    my $opts = shift;
    return defined($opts) && $opts =~ m@\bdeprecated\s*=\s*true\b@;
}

sub deprecation {
    return 'Marked as deprecated (deprecated=true) in the protobuf definition';
}

# The JSON name protoc assigns to a field: underscores are removed and the
# character that follows an underscore is capitalized.
sub json_name {
    my $n = shift;
    my $out = '';
    my $capitalize = 0;
    foreach my $ch (split(//, $n)) {
        if ($ch eq '_') {
            $capitalize = 1;
        }
        elsif ($capitalize) {
            $out .= uc($ch);
            $capitalize = 0;
        }
        else {
            $out .= $ch;
        }
    }
    return $out;
}

# The class name of a message, given the names of the messages that enclose it
sub class_name {
    my ($name, @parents) = @_;
    if (@parents && $msg_count{$name} > 1) {
        return join('', @parents, $name);
    }
    return $name;
}

# The range for a type name that is used in a message. The name, which can be
# qualified with the messages that enclose the type (Member, Haplotype.Member), is
# looked up from the innermost enclosing message outwards. A name that starts with
# a package (org.ga4gh.vrs.v1.Haplotype.Member) ends with the enclosing messages.
# Types that are not messages of this file keep their simple name.
sub resolve_range {
    my ($type, @parents) = @_;
    my @qualifier = split(/\./, $type);
    my $name = pop(@qualifier);
    my @scopes = ();
    for (my $i = $#parents; $i >= -1; $i--) {
        push(@scopes, join('.', @parents[0..$i], @qualifier));
    }
    for (my $i = 1; $i <= $#qualifier; $i++) {
        push(@scopes, join('.', @qualifier[$i..$#qualifier]));
    }
    foreach my $scope (@scopes) {
        if ($scoped{$scope} && $scoped{$scope}->{$name}) {
            return $scoped{$scope}->{$name};
        }
    }
    return $name;
}

sub dump_permissible_values {
    my ($indent, $pvs) = @_;
    my $out = "${indent}permissible_values: \n";
    foreach my $pv (@$pvs) {
        my $block = Dump({$pv->[0] => $pv->[1]});
        $block =~ s@^\-\-\- *\n@@;
        $block =~ s@^@$indent  @gm;
        $out .= $block;
    }
    chomp $out;
    return $out;
}
