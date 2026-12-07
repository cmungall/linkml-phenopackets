# Auto generated from phenopackets.yaml by pythongen.py version: 0.0.1
# Schema: phenopackets
#
# id: https://w3id.org/linkml/phenopackets/phenopackets
# description: Automatic translation of phenopackets protobuf to LinkML.
# license: https://creativecommons.org/publicdomain/zero/1.0/

import dataclasses
import re
from dataclasses import dataclass
from datetime import (
    date,
    datetime,
    time
)
from typing import (
    Any,
    ClassVar,
    Dict,
    List,
    Optional,
    Union
)

from jsonasobj2 import (
    JsonObj,
    as_dict
)
from linkml_runtime.linkml_model.meta import (
    EnumDefinition,
    PermissibleValue,
    PvFormulaOptions
)
from linkml_runtime.utils.curienamespace import CurieNamespace
from linkml_runtime.utils.enumerations import EnumDefinitionImpl
from linkml_runtime.utils.formatutils import (
    camelcase,
    sfx,
    underscore
)
from linkml_runtime.utils.metamodelcore import (
    bnode,
    empty_dict,
    empty_list
)
from linkml_runtime.utils.slot import Slot
from linkml_runtime.utils.yamlutils import (
    YAMLRoot,
    extended_float,
    extended_int,
    extended_str
)
from rdflib import (
    Namespace,
    URIRef
)

from linkml_runtime.linkml_model.types import Boolean, Double, Integer, String
from linkml_runtime.utils.metamodelcore import Bool

metamodel_version = "1.12.0"
version = None

# Namespaces
ARGO = CurieNamespace('ARGO', 'https://docs.icgc-argo.org/dictionary/')
FHIR = CurieNamespace('FHIR', 'http://hl7.org/fhir/')
GENO = CurieNamespace('GENO', 'http://purl.obolibrary.org/obo/GENO_')
HP = CurieNamespace('HP', 'http://purl.obolibrary.org/obo/HP_')
LOINC = CurieNamespace('LOINC', 'https://loinc.org/')
MONDO = CurieNamespace('MONDO', 'http://purl.obolibrary.org/obo/MONDO_')
NCIT = CurieNamespace('NCIT', 'http://purl.obolibrary.org/obo/NCIT_')
UBERON = CurieNamespace('UBERON', 'http://purl.obolibrary.org/obo/UBERON_')
UCUM = CurieNamespace('UCUM', 'http://unitsofmeasure.org/')
UO = CurieNamespace('UO', 'http://purl.obolibrary.org/obo/UO_')
ANY_NS = CurieNamespace('any', 'https://w3id.org/linkml/phenopackets/any/')
BASE = CurieNamespace('base', 'https://w3id.org/linkml/phenopackets/base/')
BIOSAMPLE = CurieNamespace('biosample', 'https://w3id.org/linkml/phenopackets/biosample/')
DISEASE = CurieNamespace('disease', 'https://w3id.org/linkml/phenopackets/disease/')
INDIVIDUAL = CurieNamespace('individual', 'https://w3id.org/linkml/phenopackets/individual/')
INTERPRETATION = CurieNamespace('interpretation', 'https://w3id.org/linkml/phenopackets/interpretation/')
LINKML = CurieNamespace('linkml', 'https://w3id.org/linkml/')
MEASUREMENT = CurieNamespace('measurement', 'https://w3id.org/linkml/phenopackets/measurement/')
MEDICAL_ACTION = CurieNamespace('medical_action', 'https://w3id.org/linkml/phenopackets/medical_action/')
META_DATA = CurieNamespace('meta_data', 'https://w3id.org/linkml/phenopackets/meta_data/')
PEDIGREE = CurieNamespace('pedigree', 'https://w3id.org/linkml/phenopackets/pedigree/')
PHENOPACKETS = CurieNamespace('phenopackets', 'https://w3id.org/linkml/phenopackets/phenopackets/')
PHENOTYPIC_FEATURE = CurieNamespace('phenotypic_feature', 'https://w3id.org/linkml/phenopackets/phenotypic_feature/')
TIMESTAMP = CurieNamespace('timestamp', 'https://w3id.org/linkml/phenopackets/timestamp/')
VRS = CurieNamespace('vrs', 'https://w3id.org/linkml/phenopackets/vrs/')
VRSATILE = CurieNamespace('vrsatile', 'https://w3id.org/linkml/phenopackets/vrsatile/')
DEFAULT_ = PHENOPACKETS


# Types

# Class references
class DictionaryEntryKey(extended_str):
    pass


class OntologyClassId(extended_str):
    pass


@dataclass(repr=False)
class Cohort(YAMLRoot):
    """
    A group of individuals related in some phenotypic or genotypic aspect.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PHENOPACKETS["Cohort"]
    class_class_curie: ClassVar[str] = "phenopackets:Cohort"
    class_name: ClassVar[str] = "Cohort"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Cohort

    id: str = None
    members: Union[Union[dict, "Phenopacket"], list[Union[dict, "Phenopacket"]]] = None
    metaData: Union[dict, "MetaData"] = None
    description: Optional[str] = None
    files: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self._is_empty(self.members):
            self.MissingRequiredField("members")
        self._normalize_inlined_as_list(slot_name="members", slot_type=Phenopacket, key_name="id", keyed=False)

        if self._is_empty(self.metaData):
            self.MissingRequiredField("metaData")
        if not isinstance(self.metaData, MetaData):
            self.metaData = MetaData(**as_dict(self.metaData))

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="files", slot_type=File, key_name="uri", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Family(YAMLRoot):
    """
    Phenotype, sample and pedigree data required for a genomic diagnosis. Equivalent to the Genomics England
    InterpretationRequestRD
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PHENOPACKETS["Family"]
    class_class_curie: ClassVar[str] = "phenopackets:Family"
    class_name: ClassVar[str] = "Family"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Family

    id: str = None
    metaData: Union[dict, "MetaData"] = None
    pedigree: Union[dict, "Pedigree"] = None
    proband: Union[dict, "Phenopacket"] = None
    consanguinousParents: Optional[Union[bool, Bool]] = None
    files: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    relatives: Optional[Union[Union[dict, "Phenopacket"], list[Union[dict, "Phenopacket"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self._is_empty(self.metaData):
            self.MissingRequiredField("metaData")
        if not isinstance(self.metaData, MetaData):
            self.metaData = MetaData(**as_dict(self.metaData))

        if self._is_empty(self.pedigree):
            self.MissingRequiredField("pedigree")
        if not isinstance(self.pedigree, Pedigree):
            self.pedigree = Pedigree(**as_dict(self.pedigree))

        if self._is_empty(self.proband):
            self.MissingRequiredField("proband")
        if not isinstance(self.proband, Phenopacket):
            self.proband = Phenopacket(**as_dict(self.proband))

        if self.consanguinousParents is not None and not isinstance(self.consanguinousParents, Bool):
            self.consanguinousParents = Bool(self.consanguinousParents)

        self._normalize_inlined_as_list(slot_name="files", slot_type=File, key_name="uri", keyed=False)

        self._normalize_inlined_as_list(slot_name="relatives", slot_type=Phenopacket, key_name="id", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Phenopacket(YAMLRoot):
    """
    An anonymous phenotypic description of an individual or biosample with potential genes of interest and/or
    diagnoses. This is a bundle of high-level concepts with no specifically defined relational concepts. It is
    expected that the resources sharing the phenopackets will define and enforce their own semantics and level of
    requirements for included fields.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PHENOPACKETS["Phenopacket"]
    class_class_curie: ClassVar[str] = "phenopackets:Phenopacket"
    class_name: ClassVar[str] = "Phenopacket"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Phenopacket

    id: str = None
    metaData: Union[dict, "MetaData"] = None
    biosamples: Optional[Union[Union[dict, "Biosample"], list[Union[dict, "Biosample"]]]] = empty_list()
    diseases: Optional[Union[Union[dict, "Disease"], list[Union[dict, "Disease"]]]] = empty_list()
    files: Optional[Union[Union[dict, "File"], list[Union[dict, "File"]]]] = empty_list()
    interpretations: Optional[Union[Union[dict, "Interpretation"], list[Union[dict, "Interpretation"]]]] = empty_list()
    measurements: Optional[Union[Union[dict, "Measurement"], list[Union[dict, "Measurement"]]]] = empty_list()
    medicalActions: Optional[Union[Union[dict, "MedicalAction"], list[Union[dict, "MedicalAction"]]]] = empty_list()
    phenotypicFeatures: Optional[Union[Union[dict, "PhenotypicFeature"], list[Union[dict, "PhenotypicFeature"]]]] = empty_list()
    subject: Optional[Union[dict, "Individual"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self._is_empty(self.metaData):
            self.MissingRequiredField("metaData")
        if not isinstance(self.metaData, MetaData):
            self.metaData = MetaData(**as_dict(self.metaData))

        self._normalize_inlined_as_list(slot_name="biosamples", slot_type=Biosample, key_name="id", keyed=False)

        if not isinstance(self.diseases, list):
            self.diseases = [self.diseases] if self.diseases is not None else []
        self.diseases = [v if isinstance(v, Disease) else Disease(**as_dict(v)) for v in self.diseases]

        self._normalize_inlined_as_list(slot_name="files", slot_type=File, key_name="uri", keyed=False)

        self._normalize_inlined_as_list(slot_name="interpretations", slot_type=Interpretation, key_name="id", keyed=False)

        if not isinstance(self.measurements, list):
            self.measurements = [self.measurements] if self.measurements is not None else []
        self.measurements = [v if isinstance(v, Measurement) else Measurement(**as_dict(v)) for v in self.measurements]

        if not isinstance(self.medicalActions, list):
            self.medicalActions = [self.medicalActions] if self.medicalActions is not None else []
        self.medicalActions = [v if isinstance(v, MedicalAction) else MedicalAction(**as_dict(v)) for v in self.medicalActions]

        if not isinstance(self.phenotypicFeatures, list):
            self.phenotypicFeatures = [self.phenotypicFeatures] if self.phenotypicFeatures is not None else []
        self.phenotypicFeatures = [v if isinstance(v, PhenotypicFeature) else PhenotypicFeature(**as_dict(v)) for v in self.phenotypicFeatures]

        if self.subject is not None and not isinstance(self.subject, Individual):
            self.subject = Individual(**as_dict(self.subject))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Age(YAMLRoot):
    """
    In FHIR this is represented as a UCUM measurement - http://unitsofmeasure.org/trac/
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["Age"]
    class_class_curie: ClassVar[str] = "base:Age"
    class_name: ClassVar[str] = "Age"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Age

    iso8601duration: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.iso8601duration):
            self.MissingRequiredField("iso8601duration")
        if not isinstance(self.iso8601duration, str):
            self.iso8601duration = str(self.iso8601duration)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class AgeRange(YAMLRoot):
    """
    The AgeRange element is intended to be used when the age of a subject is represented by a bin, e.g., 5-10 years.
    Bins such as this are used in some situations in order to protect the privacy of study participants, whose age is
    then represented by bins such as 45-49 years, 50-54 years, 55-59 years, and so on.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["AgeRange"]
    class_class_curie: ClassVar[str] = "base:AgeRange"
    class_name: ClassVar[str] = "AgeRange"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.AgeRange

    end: Union[dict, Age] = None
    start: Union[dict, Age] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.end):
            self.MissingRequiredField("end")
        if not isinstance(self.end, Age):
            self.end = Age(**as_dict(self.end))

        if self._is_empty(self.start):
            self.MissingRequiredField("start")
        if not isinstance(self.start, Age):
            self.start = Age(**as_dict(self.start))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DictionaryEntry(YAMLRoot):
    """
    An entry of a protobuf map<string, string> field. An attribute that holds a map is multivalued and inlined as a
    dictionary of its entries, which can be written as {key: value, ...}
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["DictionaryEntry"]
    class_class_curie: ClassVar[str] = "base:DictionaryEntry"
    class_name: ClassVar[str] = "DictionaryEntry"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.DictionaryEntry

    key: Union[str, DictionaryEntryKey] = None
    value: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.key):
            self.MissingRequiredField("key")
        if not isinstance(self.key, DictionaryEntryKey):
            self.key = DictionaryEntryKey(self.key)

        if self.value is not None and not isinstance(self.value, str):
            self.value = str(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Evidence(YAMLRoot):
    """
    This element intends to represent the evidence for an assertion such as an observation of a PhenotypicFeature. We
    recommend the use of terms from the Evidence & Conclusion Ontology (ECO)
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["Evidence"]
    class_class_curie: ClassVar[str] = "base:Evidence"
    class_name: ClassVar[str] = "Evidence"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Evidence

    evidenceCode: Union[dict, "OntologyClass"] = None
    reference: Optional[Union[dict, "ExternalReference"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.evidenceCode):
            self.MissingRequiredField("evidenceCode")
        if not isinstance(self.evidenceCode, OntologyClass):
            self.evidenceCode = OntologyClass(**as_dict(self.evidenceCode))

        if self.reference is not None and not isinstance(self.reference, ExternalReference):
            self.reference = ExternalReference(**as_dict(self.reference))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ExternalReference(YAMLRoot):
    """
    This element encodes information about an external reference. One typical use case for this elements is to provide
    a reference to a published article by showing its PubMed identifier as a part of an Evidence element.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["ExternalReference"]
    class_class_curie: ClassVar[str] = "base:ExternalReference"
    class_name: ClassVar[str] = "ExternalReference"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.ExternalReference

    description: Optional[str] = None
    id: Optional[str] = None
    reference: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.id is not None and not isinstance(self.id, str):
            self.id = str(self.id)

        if self.reference is not None and not isinstance(self.reference, str):
            self.reference = str(self.reference)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class File(YAMLRoot):
    """
    This message is used for information about a file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["File"]
    class_class_curie: ClassVar[str] = "base:File"
    class_name: ClassVar[str] = "File"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.File

    uri: str = None
    fileAttributes: Optional[Union[dict[Union[str, DictionaryEntryKey], Union[dict, DictionaryEntry]], list[Union[dict, DictionaryEntry]]]] = empty_dict()
    individualToFileIdentifiers: Optional[Union[dict[Union[str, DictionaryEntryKey], Union[dict, DictionaryEntry]], list[Union[dict, DictionaryEntry]]]] = empty_dict()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.uri):
            self.MissingRequiredField("uri")
        if not isinstance(self.uri, str):
            self.uri = str(self.uri)

        self._normalize_inlined_as_dict(slot_name="fileAttributes", slot_type=DictionaryEntry, key_name="key", keyed=True)

        self._normalize_inlined_as_dict(slot_name="individualToFileIdentifiers", slot_type=DictionaryEntry, key_name="key", keyed=True)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GestationalAge(YAMLRoot):
    """
    Gestational age (or menstrual age) is the time elapsed between the first day of the last normal menstrual period
    and the day of delivery. The first day of the last menstrual period occurs approximately 2 weeks before ovulation
    and approximately 3 weeks before implantation of the blastocyst. Because most women know when their last period
    began but not when ovulation occurred, this definition traditionally has been used when estimating the expected
    date of delivery. In contrast, chronological age (or postnatal age) is the time elapsed after birth.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["GestationalAge"]
    class_class_curie: ClassVar[str] = "base:GestationalAge"
    class_name: ClassVar[str] = "GestationalAge"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.GestationalAge

    weeks: int = None
    days: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.weeks):
            self.MissingRequiredField("weeks")
        if not isinstance(self.weeks, int):
            self.weeks = int(self.weeks)

        if self.days is not None and not isinstance(self.days, int):
            self.days = int(self.days)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class OntologyClass(YAMLRoot):
    """
    A class (aka term, concept) in an ontology.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["OntologyClass"]
    class_class_curie: ClassVar[str] = "base:OntologyClass"
    class_name: ClassVar[str] = "OntologyClass"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.OntologyClass

    id: Union[str, OntologyClassId] = None
    label: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, OntologyClassId):
            self.id = OntologyClassId(self.id)

        if self._is_empty(self.label):
            self.MissingRequiredField("label")
        if not isinstance(self.label, str):
            self.label = str(self.label)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Procedure(YAMLRoot):
    """
    A clinical procedure performed on a subject. By preference a single concept to indicate both the procedure and the
    body site should be used. In cases where this is not possible, the body site should be indicated using a separate
    ontology class. e.g. {"code":{"NCIT:C51585": "Biopsy of Soft Palate"}} {"code":{"NCIT:C28743": "Punch Biopsy"},
    "body_site":{"UBERON:0003403": "skin of forearm"}} - a punch biopsy of the skin from the forearm
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["Procedure"]
    class_class_curie: ClassVar[str] = "base:Procedure"
    class_name: ClassVar[str] = "Procedure"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Procedure

    code: Union[dict, OntologyClass] = None
    bodySite: Optional[Union[dict, OntologyClass]] = None
    performed: Optional[Union[dict, "TimeElement"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.code):
            self.MissingRequiredField("code")
        if not isinstance(self.code, OntologyClass):
            self.code = OntologyClass(**as_dict(self.code))

        if self.bodySite is not None and not isinstance(self.bodySite, OntologyClass):
            self.bodySite = OntologyClass(**as_dict(self.bodySite))

        if self.performed is not None and not isinstance(self.performed, TimeElement):
            self.performed = TimeElement(**as_dict(self.performed))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeElement(YAMLRoot):
    """
    This element intends to bundle all of the various ways of denoting time or age in phenopackets schema. Starting
    with version 2, other elements will be required to use a TimeElement rather than any of the more specific
    elements. For instance, the version 1.0 of PhenotypicFeature uses an OntologyClass for the age of onset of the
    phenotypic feature. Version 2 will replace this with a `TimeElement`. This will mean that all references to time
    and age throughout the phenopacket standard are uniform. That this change was needed became obvious when trying to
    model an acute phenotypic abnormality such as an episode of fever occurring one day before admission to the
    hospital.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["TimeElement"]
    class_class_curie: ClassVar[str] = "base:TimeElement"
    class_name: ClassVar[str] = "TimeElement"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.TimeElement

    age: Optional[Union[dict, Age]] = None
    ageRange: Optional[Union[dict, AgeRange]] = None
    gestationalAge: Optional[Union[dict, GestationalAge]] = None
    interval: Optional[Union[dict, "TimeInterval"]] = None
    ontologyClass: Optional[Union[dict, OntologyClass]] = None
    timestamp: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.age is not None and not isinstance(self.age, Age):
            self.age = Age(**as_dict(self.age))

        if self.ageRange is not None and not isinstance(self.ageRange, AgeRange):
            self.ageRange = AgeRange(**as_dict(self.ageRange))

        if self.gestationalAge is not None and not isinstance(self.gestationalAge, GestationalAge):
            self.gestationalAge = GestationalAge(**as_dict(self.gestationalAge))

        if self.interval is not None and not isinstance(self.interval, TimeInterval):
            self.interval = TimeInterval(**as_dict(self.interval))

        if self.ontologyClass is not None and not isinstance(self.ontologyClass, OntologyClass):
            self.ontologyClass = OntologyClass(**as_dict(self.ontologyClass))

        if self.timestamp is not None and not isinstance(self.timestamp, str):
            self.timestamp = str(self.timestamp)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TimeInterval(YAMLRoot):
    """
    An time interval is meant to denote an interval of time whose begin and end is defined by Timestamp.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BASE["TimeInterval"]
    class_class_curie: ClassVar[str] = "base:TimeInterval"
    class_name: ClassVar[str] = "TimeInterval"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.TimeInterval

    end: str = None
    start: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.end):
            self.MissingRequiredField("end")
        if not isinstance(self.end, str):
            self.end = str(self.end)

        if self._is_empty(self.start):
            self.MissingRequiredField("start")
        if not isinstance(self.start, str):
            self.start = str(self.start)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Biosample(YAMLRoot):
    """
    A Biosample refers to a unit of biological material from which the substrate molecules (e.g. genomic DNA, RNA,
    proteins) for molecular analyses (e.g. sequencing, array hybridisation, mass-spectrometry) are extracted. Examples
    would be a tissue biopsy, a single cell from a culture for single cell genome sequencing or a protein fraction
    from a gradient centrifugation. Several instances (e.g. technical replicates) or types of experiments (e.g.
    genomic array as well as RNA-seq experiments) may refer to the same Biosample.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = BIOSAMPLE["Biosample"]
    class_class_curie: ClassVar[str] = "biosample:Biosample"
    class_name: ClassVar[str] = "Biosample"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Biosample

    id: str = None
    derivedFromId: Optional[str] = None
    description: Optional[str] = None
    diagnosticMarkers: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    files: Optional[Union[Union[dict, File], list[Union[dict, File]]]] = empty_list()
    histologicalDiagnosis: Optional[Union[dict, OntologyClass]] = None
    individualId: Optional[str] = None
    materialSample: Optional[Union[dict, OntologyClass]] = None
    measurements: Optional[Union[Union[dict, "Measurement"], list[Union[dict, "Measurement"]]]] = empty_list()
    pathologicalStage: Optional[Union[dict, OntologyClass]] = None
    pathologicalTnmFinding: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    phenotypicFeatures: Optional[Union[Union[dict, "PhenotypicFeature"], list[Union[dict, "PhenotypicFeature"]]]] = empty_list()
    procedure: Optional[Union[dict, Procedure]] = None
    sampleProcessing: Optional[Union[dict, OntologyClass]] = None
    sampleStorage: Optional[Union[dict, OntologyClass]] = None
    sampleType: Optional[Union[dict, OntologyClass]] = None
    sampledTissue: Optional[Union[dict, OntologyClass]] = None
    taxonomy: Optional[Union[dict, OntologyClass]] = None
    timeOfCollection: Optional[Union[dict, TimeElement]] = None
    tumorGrade: Optional[Union[dict, OntologyClass]] = None
    tumorProgression: Optional[Union[dict, OntologyClass]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self.derivedFromId is not None and not isinstance(self.derivedFromId, str):
            self.derivedFromId = str(self.derivedFromId)

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="diagnosticMarkers", slot_type=OntologyClass, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="files", slot_type=File, key_name="uri", keyed=False)

        if self.histologicalDiagnosis is not None and not isinstance(self.histologicalDiagnosis, OntologyClass):
            self.histologicalDiagnosis = OntologyClass(**as_dict(self.histologicalDiagnosis))

        if self.individualId is not None and not isinstance(self.individualId, str):
            self.individualId = str(self.individualId)

        if self.materialSample is not None and not isinstance(self.materialSample, OntologyClass):
            self.materialSample = OntologyClass(**as_dict(self.materialSample))

        if not isinstance(self.measurements, list):
            self.measurements = [self.measurements] if self.measurements is not None else []
        self.measurements = [v if isinstance(v, Measurement) else Measurement(**as_dict(v)) for v in self.measurements]

        if self.pathologicalStage is not None and not isinstance(self.pathologicalStage, OntologyClass):
            self.pathologicalStage = OntologyClass(**as_dict(self.pathologicalStage))

        self._normalize_inlined_as_list(slot_name="pathologicalTnmFinding", slot_type=OntologyClass, key_name="id", keyed=True)

        if not isinstance(self.phenotypicFeatures, list):
            self.phenotypicFeatures = [self.phenotypicFeatures] if self.phenotypicFeatures is not None else []
        self.phenotypicFeatures = [v if isinstance(v, PhenotypicFeature) else PhenotypicFeature(**as_dict(v)) for v in self.phenotypicFeatures]

        if self.procedure is not None and not isinstance(self.procedure, Procedure):
            self.procedure = Procedure(**as_dict(self.procedure))

        if self.sampleProcessing is not None and not isinstance(self.sampleProcessing, OntologyClass):
            self.sampleProcessing = OntologyClass(**as_dict(self.sampleProcessing))

        if self.sampleStorage is not None and not isinstance(self.sampleStorage, OntologyClass):
            self.sampleStorage = OntologyClass(**as_dict(self.sampleStorage))

        if self.sampleType is not None and not isinstance(self.sampleType, OntologyClass):
            self.sampleType = OntologyClass(**as_dict(self.sampleType))

        if self.sampledTissue is not None and not isinstance(self.sampledTissue, OntologyClass):
            self.sampledTissue = OntologyClass(**as_dict(self.sampledTissue))

        if self.taxonomy is not None and not isinstance(self.taxonomy, OntologyClass):
            self.taxonomy = OntologyClass(**as_dict(self.taxonomy))

        if self.timeOfCollection is not None and not isinstance(self.timeOfCollection, TimeElement):
            self.timeOfCollection = TimeElement(**as_dict(self.timeOfCollection))

        if self.tumorGrade is not None and not isinstance(self.tumorGrade, OntologyClass):
            self.tumorGrade = OntologyClass(**as_dict(self.tumorGrade))

        if self.tumorProgression is not None and not isinstance(self.tumorProgression, OntologyClass):
            self.tumorProgression = OntologyClass(**as_dict(self.tumorProgression))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Disease(YAMLRoot):
    """
    Message to indicate a disease (diagnosis) and its recorded onset.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = DISEASE["Disease"]
    class_class_curie: ClassVar[str] = "disease:Disease"
    class_name: ClassVar[str] = "Disease"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Disease

    term: Union[dict, OntologyClass] = None
    clinicalTnmFinding: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    diseaseStage: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    excluded: Optional[Union[bool, Bool]] = None
    laterality: Optional[Union[dict, OntologyClass]] = None
    onset: Optional[Union[dict, TimeElement]] = None
    primarySite: Optional[Union[dict, OntologyClass]] = None
    resolution: Optional[Union[dict, TimeElement]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.term):
            self.MissingRequiredField("term")
        if not isinstance(self.term, OntologyClass):
            self.term = OntologyClass(**as_dict(self.term))

        self._normalize_inlined_as_list(slot_name="clinicalTnmFinding", slot_type=OntologyClass, key_name="id", keyed=True)

        self._normalize_inlined_as_list(slot_name="diseaseStage", slot_type=OntologyClass, key_name="id", keyed=True)

        if self.excluded is not None and not isinstance(self.excluded, Bool):
            self.excluded = Bool(self.excluded)

        if self.laterality is not None and not isinstance(self.laterality, OntologyClass):
            self.laterality = OntologyClass(**as_dict(self.laterality))

        if self.onset is not None and not isinstance(self.onset, TimeElement):
            self.onset = TimeElement(**as_dict(self.onset))

        if self.primarySite is not None and not isinstance(self.primarySite, OntologyClass):
            self.primarySite = OntologyClass(**as_dict(self.primarySite))

        if self.resolution is not None and not isinstance(self.resolution, TimeElement):
            self.resolution = TimeElement(**as_dict(self.resolution))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Diagnosis(YAMLRoot):
    """
    The diagnosis element is meant to refer to the disease that is inferred to be present in the individual or family
    being analyzed. The diagnosis can be made by means of an analysis of the phenotypic or the genomic findings or
    both. The element is optional because if the **resolution_status** is **UNSOLVED** then there is no diagnosis.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INTERPRETATION["Diagnosis"]
    class_class_curie: ClassVar[str] = "interpretation:Diagnosis"
    class_name: ClassVar[str] = "Diagnosis"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Diagnosis

    disease: Union[dict, OntologyClass] = None
    genomicInterpretations: Optional[Union[Union[dict, "GenomicInterpretation"], list[Union[dict, "GenomicInterpretation"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.disease):
            self.MissingRequiredField("disease")
        if not isinstance(self.disease, OntologyClass):
            self.disease = OntologyClass(**as_dict(self.disease))

        self._normalize_inlined_as_list(slot_name="genomicInterpretations", slot_type=GenomicInterpretation, key_name="subjectOrBiosampleId", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GenomicInterpretation(YAMLRoot):
    """
    A statement about the contribution of a genomic element towards the observed phenotype.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INTERPRETATION["GenomicInterpretation"]
    class_class_curie: ClassVar[str] = "interpretation:GenomicInterpretation"
    class_name: ClassVar[str] = "GenomicInterpretation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.GenomicInterpretation

    subjectOrBiosampleId: str = None
    gene: Optional[Union[dict, "GeneDescriptor"]] = None
    interpretationStatus: Optional[Union[str, "InterpretationStatus"]] = None
    variantInterpretation: Optional[Union[dict, "VariantInterpretation"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.subjectOrBiosampleId):
            self.MissingRequiredField("subjectOrBiosampleId")
        if not isinstance(self.subjectOrBiosampleId, str):
            self.subjectOrBiosampleId = str(self.subjectOrBiosampleId)

        if self.gene is not None and not isinstance(self.gene, GeneDescriptor):
            self.gene = GeneDescriptor(**as_dict(self.gene))

        if self.interpretationStatus is not None and not isinstance(self.interpretationStatus, InterpretationStatus):
            self.interpretationStatus = InterpretationStatus(self.interpretationStatus)

        if self.variantInterpretation is not None and not isinstance(self.variantInterpretation, VariantInterpretation):
            self.variantInterpretation = VariantInterpretation(**as_dict(self.variantInterpretation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Interpretation(YAMLRoot):
    """
    This message intends to represent the interpretation of a genomic analysis, such as the report from a diagnostic
    laboratory.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INTERPRETATION["Interpretation"]
    class_class_curie: ClassVar[str] = "interpretation:Interpretation"
    class_name: ClassVar[str] = "Interpretation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Interpretation

    id: str = None
    diagnosis: Optional[Union[dict, Diagnosis]] = None
    progressStatus: Optional[Union[str, "ProgressStatus"]] = None
    summary: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self.diagnosis is not None and not isinstance(self.diagnosis, Diagnosis):
            self.diagnosis = Diagnosis(**as_dict(self.diagnosis))

        if self.progressStatus is not None and not isinstance(self.progressStatus, ProgressStatus):
            self.progressStatus = ProgressStatus(self.progressStatus)

        if self.summary is not None and not isinstance(self.summary, str):
            self.summary = str(self.summary)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VariantInterpretation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INTERPRETATION["VariantInterpretation"]
    class_class_curie: ClassVar[str] = "interpretation:VariantInterpretation"
    class_name: ClassVar[str] = "VariantInterpretation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VariantInterpretation

    variationDescriptor: Union[dict, "VariationDescriptor"] = None
    acmgPathogenicityClassification: Optional[Union[str, "AcmgPathogenicityClassification"]] = None
    therapeuticActionability: Optional[Union[str, "TherapeuticActionability"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.variationDescriptor):
            self.MissingRequiredField("variationDescriptor")
        if not isinstance(self.variationDescriptor, VariationDescriptor):
            self.variationDescriptor = VariationDescriptor(**as_dict(self.variationDescriptor))

        if self.acmgPathogenicityClassification is not None and not isinstance(self.acmgPathogenicityClassification, AcmgPathogenicityClassification):
            self.acmgPathogenicityClassification = AcmgPathogenicityClassification(self.acmgPathogenicityClassification)

        if self.therapeuticActionability is not None and not isinstance(self.therapeuticActionability, TherapeuticActionability):
            self.therapeuticActionability = TherapeuticActionability(self.therapeuticActionability)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Individual(YAMLRoot):
    """
    An individual (or subject) typically corresponds to an individual human or another organism.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INDIVIDUAL["Individual"]
    class_class_curie: ClassVar[str] = "individual:Individual"
    class_name: ClassVar[str] = "Individual"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Individual

    id: str = None
    alternateIds: Optional[Union[str, list[str]]] = empty_list()
    dateOfBirth: Optional[str] = None
    gender: Optional[Union[dict, OntologyClass]] = None
    karyotypicSex: Optional[Union[str, "KaryotypicSex"]] = None
    sex: Optional[Union[str, "Sex"]] = None
    taxonomy: Optional[Union[dict, OntologyClass]] = None
    timeAtLastEncounter: Optional[Union[dict, TimeElement]] = None
    vitalStatus: Optional[Union[dict, "VitalStatus"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if not isinstance(self.alternateIds, list):
            self.alternateIds = [self.alternateIds] if self.alternateIds is not None else []
        self.alternateIds = [v if isinstance(v, str) else str(v) for v in self.alternateIds]

        if self.dateOfBirth is not None and not isinstance(self.dateOfBirth, str):
            self.dateOfBirth = str(self.dateOfBirth)

        if self.gender is not None and not isinstance(self.gender, OntologyClass):
            self.gender = OntologyClass(**as_dict(self.gender))

        if self.karyotypicSex is not None and not isinstance(self.karyotypicSex, KaryotypicSex):
            self.karyotypicSex = KaryotypicSex(self.karyotypicSex)

        if self.sex is not None and not isinstance(self.sex, Sex):
            self.sex = Sex(self.sex)

        if self.taxonomy is not None and not isinstance(self.taxonomy, OntologyClass):
            self.taxonomy = OntologyClass(**as_dict(self.taxonomy))

        if self.timeAtLastEncounter is not None and not isinstance(self.timeAtLastEncounter, TimeElement):
            self.timeAtLastEncounter = TimeElement(**as_dict(self.timeAtLastEncounter))

        if self.vitalStatus is not None and not isinstance(self.vitalStatus, VitalStatus):
            self.vitalStatus = VitalStatus(**as_dict(self.vitalStatus))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VitalStatus(YAMLRoot):
    """
    This element can be used to report whether the individual is living or dead at the timepoint when the phenopacket
    was created (or if the status is unknown).
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = INDIVIDUAL["VitalStatus"]
    class_class_curie: ClassVar[str] = "individual:VitalStatus"
    class_name: ClassVar[str] = "VitalStatus"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VitalStatus

    causeOfDeath: Optional[Union[dict, OntologyClass]] = None
    status: Optional[Union[str, "Status"]] = None
    survivalTimeInDays: Optional[int] = None
    timeOfDeath: Optional[Union[dict, TimeElement]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.causeOfDeath is not None and not isinstance(self.causeOfDeath, OntologyClass):
            self.causeOfDeath = OntologyClass(**as_dict(self.causeOfDeath))

        if self.status is not None and not isinstance(self.status, Status):
            self.status = Status(self.status)

        if self.survivalTimeInDays is not None and not isinstance(self.survivalTimeInDays, int):
            self.survivalTimeInDays = int(self.survivalTimeInDays)

        if self.timeOfDeath is not None and not isinstance(self.timeOfDeath, TimeElement):
            self.timeOfDeath = TimeElement(**as_dict(self.timeOfDeath))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ComplexValue(YAMLRoot):
    """
    This element is intended for complex measurements, such as blood pressure where more than one component quantity
    is required to describe the measurement.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["ComplexValue"]
    class_class_curie: ClassVar[str] = "measurement:ComplexValue"
    class_name: ClassVar[str] = "ComplexValue"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.ComplexValue

    typedQuantities: Union[Union[dict, "TypedQuantity"], list[Union[dict, "TypedQuantity"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.typedQuantities):
            self.MissingRequiredField("typedQuantities")
        if not isinstance(self.typedQuantities, list):
            self.typedQuantities = [self.typedQuantities] if self.typedQuantities is not None else []
        self.typedQuantities = [v if isinstance(v, TypedQuantity) else TypedQuantity(**as_dict(v)) for v in self.typedQuantities]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Measurement(YAMLRoot):
    """
    The measurement element is used to record individual measurements. It can capture quantitative, ordinal (e.g.,
    absent/present), or categorical measurements.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["Measurement"]
    class_class_curie: ClassVar[str] = "measurement:Measurement"
    class_name: ClassVar[str] = "Measurement"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Measurement

    assay: Union[dict, OntologyClass] = None
    complexValue: Optional[Union[dict, ComplexValue]] = None
    description: Optional[str] = None
    procedure: Optional[Union[dict, Procedure]] = None
    timeObserved: Optional[Union[dict, TimeElement]] = None
    value: Optional[Union[dict, "Value"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.assay):
            self.MissingRequiredField("assay")
        if not isinstance(self.assay, OntologyClass):
            self.assay = OntologyClass(**as_dict(self.assay))

        if self.complexValue is not None and not isinstance(self.complexValue, ComplexValue):
            self.complexValue = ComplexValue(**as_dict(self.complexValue))

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if self.procedure is not None and not isinstance(self.procedure, Procedure):
            self.procedure = Procedure(**as_dict(self.procedure))

        if self.timeObserved is not None and not isinstance(self.timeObserved, TimeElement):
            self.timeObserved = TimeElement(**as_dict(self.timeObserved))

        if self.value is not None and not isinstance(self.value, Value):
            self.value = Value(**as_dict(self.value))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Quantity(YAMLRoot):
    """
    This element is meant to denote quantities of items such as medications. The unit of a dose can be expressed with
    NCIT terms such as Milligram, Microgram, or Unit. The value should be expressed as a number.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["Quantity"]
    class_class_curie: ClassVar[str] = "measurement:Quantity"
    class_name: ClassVar[str] = "Quantity"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Quantity

    unit: Union[dict, OntologyClass] = None
    value: float = None
    referenceRange: Optional[Union[dict, "ReferenceRange"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.unit):
            self.MissingRequiredField("unit")
        if not isinstance(self.unit, OntologyClass):
            self.unit = OntologyClass(**as_dict(self.unit))

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, float):
            self.value = float(self.value)

        if self.referenceRange is not None and not isinstance(self.referenceRange, ReferenceRange):
            self.referenceRange = ReferenceRange(**as_dict(self.referenceRange))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ReferenceRange(YAMLRoot):
    """
    This elements is provided to support the Measurement element, which can be used to report a numerical value such
    as LOINC:26515-7, Platelets [#/volume] in Blood. The normal range for circulating platelets is 150,000 to 450,000
    platelets per microliter.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["ReferenceRange"]
    class_class_curie: ClassVar[str] = "measurement:ReferenceRange"
    class_name: ClassVar[str] = "ReferenceRange"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.ReferenceRange

    high: float = None
    low: float = None
    unit: Union[dict, OntologyClass] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.high):
            self.MissingRequiredField("high")
        if not isinstance(self.high, float):
            self.high = float(self.high)

        if self._is_empty(self.low):
            self.MissingRequiredField("low")
        if not isinstance(self.low, float):
            self.low = float(self.low)

        if self._is_empty(self.unit):
            self.MissingRequiredField("unit")
        if not isinstance(self.unit, OntologyClass):
            self.unit = OntologyClass(**as_dict(self.unit))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TypedQuantity(YAMLRoot):
    """
    For complex measurements, such as blood pressure where more than one component quantity is required to describe
    the measurement
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["TypedQuantity"]
    class_class_curie: ClassVar[str] = "measurement:TypedQuantity"
    class_name: ClassVar[str] = "TypedQuantity"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.TypedQuantity

    quantity: Union[dict, Quantity] = None
    type: Union[dict, OntologyClass] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.quantity):
            self.MissingRequiredField("quantity")
        if not isinstance(self.quantity, Quantity):
            self.quantity = Quantity(**as_dict(self.quantity))

        if self._is_empty(self.type):
            self.MissingRequiredField("type")
        if not isinstance(self.type, OntologyClass):
            self.type = OntologyClass(**as_dict(self.type))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Value(YAMLRoot):
    """
    The value element is meant to be used as part of the Measurement element, and it represents the outcome of a
    measurment.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEASUREMENT["Value"]
    class_class_curie: ClassVar[str] = "measurement:Value"
    class_name: ClassVar[str] = "Value"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Value

    ontologyClass: Optional[Union[dict, OntologyClass]] = None
    quantity: Optional[Union[dict, Quantity]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.ontologyClass is not None and not isinstance(self.ontologyClass, OntologyClass):
            self.ontologyClass = OntologyClass(**as_dict(self.ontologyClass))

        if self.quantity is not None and not isinstance(self.quantity, Quantity):
            self.quantity = Quantity(**as_dict(self.quantity))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DoseInterval(YAMLRoot):
    """
    e.g. 50mg/ml 3 times daily for two weeks
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEDICAL_ACTION["DoseInterval"]
    class_class_curie: ClassVar[str] = "medical_action:DoseInterval"
    class_name: ClassVar[str] = "DoseInterval"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.DoseInterval

    interval: Union[dict, TimeInterval] = None
    quantity: Union[dict, Quantity] = None
    scheduleFrequency: Union[dict, OntologyClass] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.interval):
            self.MissingRequiredField("interval")
        if not isinstance(self.interval, TimeInterval):
            self.interval = TimeInterval(**as_dict(self.interval))

        if self._is_empty(self.quantity):
            self.MissingRequiredField("quantity")
        if not isinstance(self.quantity, Quantity):
            self.quantity = Quantity(**as_dict(self.quantity))

        if self._is_empty(self.scheduleFrequency):
            self.MissingRequiredField("scheduleFrequency")
        if not isinstance(self.scheduleFrequency, OntologyClass):
            self.scheduleFrequency = OntologyClass(**as_dict(self.scheduleFrequency))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MedicalAction(YAMLRoot):
    """
    medication, procedure, other actions taken for clinical management
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEDICAL_ACTION["MedicalAction"]
    class_class_curie: ClassVar[str] = "medical_action:MedicalAction"
    class_name: ClassVar[str] = "MedicalAction"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.MedicalAction

    adverseEvents: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    procedure: Optional[Union[dict, Procedure]] = None
    radiationTherapy: Optional[Union[dict, "RadiationTherapy"]] = None
    responseToTreatment: Optional[Union[dict, OntologyClass]] = None
    therapeuticRegimen: Optional[Union[dict, "TherapeuticRegimen"]] = None
    treatment: Optional[Union[dict, "Treatment"]] = None
    treatmentIntent: Optional[Union[dict, OntologyClass]] = None
    treatmentTarget: Optional[Union[dict, OntologyClass]] = None
    treatmentTerminationReason: Optional[Union[dict, OntologyClass]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        self._normalize_inlined_as_list(slot_name="adverseEvents", slot_type=OntologyClass, key_name="id", keyed=True)

        if self.procedure is not None and not isinstance(self.procedure, Procedure):
            self.procedure = Procedure(**as_dict(self.procedure))

        if self.radiationTherapy is not None and not isinstance(self.radiationTherapy, RadiationTherapy):
            self.radiationTherapy = RadiationTherapy(**as_dict(self.radiationTherapy))

        if self.responseToTreatment is not None and not isinstance(self.responseToTreatment, OntologyClass):
            self.responseToTreatment = OntologyClass(**as_dict(self.responseToTreatment))

        if self.therapeuticRegimen is not None and not isinstance(self.therapeuticRegimen, TherapeuticRegimen):
            self.therapeuticRegimen = TherapeuticRegimen(**as_dict(self.therapeuticRegimen))

        if self.treatment is not None and not isinstance(self.treatment, Treatment):
            self.treatment = Treatment(**as_dict(self.treatment))

        if self.treatmentIntent is not None and not isinstance(self.treatmentIntent, OntologyClass):
            self.treatmentIntent = OntologyClass(**as_dict(self.treatmentIntent))

        if self.treatmentTarget is not None and not isinstance(self.treatmentTarget, OntologyClass):
            self.treatmentTarget = OntologyClass(**as_dict(self.treatmentTarget))

        if self.treatmentTerminationReason is not None and not isinstance(self.treatmentTerminationReason, OntologyClass):
            self.treatmentTerminationReason = OntologyClass(**as_dict(self.treatmentTerminationReason))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RadiationTherapy(YAMLRoot):
    """
    RadiationTherapy
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEDICAL_ACTION["RadiationTherapy"]
    class_class_curie: ClassVar[str] = "medical_action:RadiationTherapy"
    class_name: ClassVar[str] = "RadiationTherapy"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.RadiationTherapy

    bodySite: Union[dict, OntologyClass] = None
    dosage: int = None
    fractions: int = None
    modality: Union[dict, OntologyClass] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.bodySite):
            self.MissingRequiredField("bodySite")
        if not isinstance(self.bodySite, OntologyClass):
            self.bodySite = OntologyClass(**as_dict(self.bodySite))

        if self._is_empty(self.dosage):
            self.MissingRequiredField("dosage")
        if not isinstance(self.dosage, int):
            self.dosage = int(self.dosage)

        if self._is_empty(self.fractions):
            self.MissingRequiredField("fractions")
        if not isinstance(self.fractions, int):
            self.fractions = int(self.fractions)

        if self._is_empty(self.modality):
            self.MissingRequiredField("modality")
        if not isinstance(self.modality, OntologyClass):
            self.modality = OntologyClass(**as_dict(self.modality))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class TherapeuticRegimen(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEDICAL_ACTION["TherapeuticRegimen"]
    class_class_curie: ClassVar[str] = "medical_action:TherapeuticRegimen"
    class_name: ClassVar[str] = "TherapeuticRegimen"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.TherapeuticRegimen

    endTime: Optional[Union[dict, TimeElement]] = None
    externalReference: Optional[Union[dict, ExternalReference]] = None
    ontologyClass: Optional[Union[dict, OntologyClass]] = None
    regimenStatus: Optional[Union[str, "RegimenStatus"]] = None
    startTime: Optional[Union[dict, TimeElement]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.endTime is not None and not isinstance(self.endTime, TimeElement):
            self.endTime = TimeElement(**as_dict(self.endTime))

        if self.externalReference is not None and not isinstance(self.externalReference, ExternalReference):
            self.externalReference = ExternalReference(**as_dict(self.externalReference))

        if self.ontologyClass is not None and not isinstance(self.ontologyClass, OntologyClass):
            self.ontologyClass = OntologyClass(**as_dict(self.ontologyClass))

        if self.regimenStatus is not None and not isinstance(self.regimenStatus, RegimenStatus):
            self.regimenStatus = RegimenStatus(self.regimenStatus)

        if self.startTime is not None and not isinstance(self.startTime, TimeElement):
            self.startTime = TimeElement(**as_dict(self.startTime))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Treatment(YAMLRoot):
    """
    treatment with an agent, such as a drug
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = MEDICAL_ACTION["Treatment"]
    class_class_curie: ClassVar[str] = "medical_action:Treatment"
    class_name: ClassVar[str] = "Treatment"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Treatment

    agent: Union[dict, OntologyClass] = None
    cumulativeDose: Optional[Union[dict, Quantity]] = None
    doseIntervals: Optional[Union[Union[dict, DoseInterval], list[Union[dict, DoseInterval]]]] = empty_list()
    drugType: Optional[Union[str, "DrugType"]] = None
    routeOfAdministration: Optional[Union[dict, OntologyClass]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.agent):
            self.MissingRequiredField("agent")
        if not isinstance(self.agent, OntologyClass):
            self.agent = OntologyClass(**as_dict(self.agent))

        if self.cumulativeDose is not None and not isinstance(self.cumulativeDose, Quantity):
            self.cumulativeDose = Quantity(**as_dict(self.cumulativeDose))

        if not isinstance(self.doseIntervals, list):
            self.doseIntervals = [self.doseIntervals] if self.doseIntervals is not None else []
        self.doseIntervals = [v if isinstance(v, DoseInterval) else DoseInterval(**as_dict(v)) for v in self.doseIntervals]

        if self.drugType is not None and not isinstance(self.drugType, DrugType):
            self.drugType = DrugType(self.drugType)

        if self.routeOfAdministration is not None and not isinstance(self.routeOfAdministration, OntologyClass):
            self.routeOfAdministration = OntologyClass(**as_dict(self.routeOfAdministration))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MetaData(YAMLRoot):
    """
    This element contains structured definitions of the resources and ontologies used within the phenopacket. It is
    considered to be a required element of a valid Phenopacket and application Q/C software should check this.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = META_DATA["MetaData"]
    class_class_curie: ClassVar[str] = "meta_data:MetaData"
    class_name: ClassVar[str] = "MetaData"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.MetaData

    created: str = None
    createdBy: str = None
    phenopacketSchemaVersion: str = None
    externalReferences: Optional[Union[Union[dict, ExternalReference], list[Union[dict, ExternalReference]]]] = empty_list()
    resources: Optional[Union[Union[dict, "Resource"], list[Union[dict, "Resource"]]]] = empty_list()
    submittedBy: Optional[str] = None
    updates: Optional[Union[Union[dict, "Update"], list[Union[dict, "Update"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.created):
            self.MissingRequiredField("created")
        if not isinstance(self.created, str):
            self.created = str(self.created)

        if self._is_empty(self.createdBy):
            self.MissingRequiredField("createdBy")
        if not isinstance(self.createdBy, str):
            self.createdBy = str(self.createdBy)

        if self._is_empty(self.phenopacketSchemaVersion):
            self.MissingRequiredField("phenopacketSchemaVersion")
        if not isinstance(self.phenopacketSchemaVersion, str):
            self.phenopacketSchemaVersion = str(self.phenopacketSchemaVersion)

        if not isinstance(self.externalReferences, list):
            self.externalReferences = [self.externalReferences] if self.externalReferences is not None else []
        self.externalReferences = [v if isinstance(v, ExternalReference) else ExternalReference(**as_dict(v)) for v in self.externalReferences]

        self._normalize_inlined_as_list(slot_name="resources", slot_type=Resource, key_name="id", keyed=False)

        if self.submittedBy is not None and not isinstance(self.submittedBy, str):
            self.submittedBy = str(self.submittedBy)

        self._normalize_inlined_as_list(slot_name="updates", slot_type=Update, key_name="timestamp", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Resource(YAMLRoot):
    """
    Description of an external resource used for referencing an object. For example the resource may be an ontology
    such as the HPO or SNOMED.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = META_DATA["Resource"]
    class_class_curie: ClassVar[str] = "meta_data:Resource"
    class_name: ClassVar[str] = "Resource"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Resource

    id: str = None
    iriPrefix: str = None
    name: str = None
    namespacePrefix: str = None
    url: str = None
    version: str = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self._is_empty(self.iriPrefix):
            self.MissingRequiredField("iriPrefix")
        if not isinstance(self.iriPrefix, str):
            self.iriPrefix = str(self.iriPrefix)

        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.namespacePrefix):
            self.MissingRequiredField("namespacePrefix")
        if not isinstance(self.namespacePrefix, str):
            self.namespacePrefix = str(self.namespacePrefix)

        if self._is_empty(self.url):
            self.MissingRequiredField("url")
        if not isinstance(self.url, str):
            self.url = str(self.url)

        if self._is_empty(self.version):
            self.MissingRequiredField("version")
        if not isinstance(self.version, str):
            self.version = str(self.version)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Update(YAMLRoot):
    """
    Information about when an update to a record occurred, who or what made the update and any pertinent information
    regarding the content and/or reason for the update
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = META_DATA["Update"]
    class_class_curie: ClassVar[str] = "meta_data:Update"
    class_name: ClassVar[str] = "Update"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Update

    timestamp: str = None
    comment: Optional[str] = None
    updatedBy: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.timestamp):
            self.MissingRequiredField("timestamp")
        if not isinstance(self.timestamp, str):
            self.timestamp = str(self.timestamp)

        if self.comment is not None and not isinstance(self.comment, str):
            self.comment = str(self.comment)

        if self.updatedBy is not None and not isinstance(self.updatedBy, str):
            self.updatedBy = str(self.updatedBy)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Pedigree(YAMLRoot):
    """
    This element is used to represent a pedigree to describe the family relationships of each sample along with their
    gender and phenotype (affected status). The information in this element is for use by programs for analysis of a
    multi-sample VCF file with exome or genome sequences of members of a family, some of whom are affected by a
    Mendelian disease.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PEDIGREE["Pedigree"]
    class_class_curie: ClassVar[str] = "pedigree:Pedigree"
    class_name: ClassVar[str] = "Pedigree"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Pedigree

    persons: Union[Union[dict, "Person"], list[Union[dict, "Person"]]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.persons):
            self.MissingRequiredField("persons")
        self._normalize_inlined_as_list(slot_name="persons", slot_type=Person, key_name="familyId", keyed=False)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Person(YAMLRoot):
    """
    The `Person` class represents a row from the PED file indicating the biological parents of the individual, their
    sex and their AffectedStatus.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PEDIGREE["Person"]
    class_class_curie: ClassVar[str] = "pedigree:Person"
    class_name: ClassVar[str] = "Person"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Person

    familyId: str = None
    individualId: str = None
    maternalId: str = None
    paternalId: str = None
    affectedStatus: Optional[Union[str, "AffectedStatus"]] = None
    sex: Optional[Union[str, "Sex"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.familyId):
            self.MissingRequiredField("familyId")
        if not isinstance(self.familyId, str):
            self.familyId = str(self.familyId)

        if self._is_empty(self.individualId):
            self.MissingRequiredField("individualId")
        if not isinstance(self.individualId, str):
            self.individualId = str(self.individualId)

        if self._is_empty(self.maternalId):
            self.MissingRequiredField("maternalId")
        if not isinstance(self.maternalId, str):
            self.maternalId = str(self.maternalId)

        if self._is_empty(self.paternalId):
            self.MissingRequiredField("paternalId")
        if not isinstance(self.paternalId, str):
            self.paternalId = str(self.paternalId)

        if self.affectedStatus is not None and not isinstance(self.affectedStatus, AffectedStatus):
            self.affectedStatus = AffectedStatus(self.affectedStatus)

        if self.sex is not None and not isinstance(self.sex, Sex):
            self.sex = Sex(self.sex)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class PhenotypicFeature(YAMLRoot):
    """
    An individual phenotypic feature, observed as either present or absent (negated), with possible onset, modifiers
    and frequency
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = PHENOTYPIC_FEATURE["PhenotypicFeature"]
    class_class_curie: ClassVar[str] = "phenotypic_feature:PhenotypicFeature"
    class_name: ClassVar[str] = "PhenotypicFeature"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.PhenotypicFeature

    type: Union[dict, OntologyClass] = None
    description: Optional[str] = None
    evidence: Optional[Union[Union[dict, Evidence], list[Union[dict, Evidence]]]] = empty_list()
    excluded: Optional[Union[bool, Bool]] = None
    modifiers: Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]] = empty_dict()
    onset: Optional[Union[dict, TimeElement]] = None
    resolution: Optional[Union[dict, TimeElement]] = None
    severity: Optional[Union[dict, OntologyClass]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.type):
            self.MissingRequiredField("type")
        if not isinstance(self.type, OntologyClass):
            self.type = OntologyClass(**as_dict(self.type))

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.evidence, list):
            self.evidence = [self.evidence] if self.evidence is not None else []
        self.evidence = [v if isinstance(v, Evidence) else Evidence(**as_dict(v)) for v in self.evidence]

        if self.excluded is not None and not isinstance(self.excluded, Bool):
            self.excluded = Bool(self.excluded)

        self._normalize_inlined_as_list(slot_name="modifiers", slot_type=OntologyClass, key_name="id", keyed=True)

        if self.onset is not None and not isinstance(self.onset, TimeElement):
            self.onset = TimeElement(**as_dict(self.onset))

        if self.resolution is not None and not isinstance(self.resolution, TimeElement):
            self.resolution = TimeElement(**as_dict(self.resolution))

        if self.severity is not None and not isinstance(self.severity, OntologyClass):
            self.severity = OntologyClass(**as_dict(self.severity))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Timestamp(YAMLRoot):
    """
    A Timestamp represents a point in time independent of any time zone or local calendar, encoded as a count of
    seconds and fractions of seconds at nanosecond resolution. The count is relative to an epoch at UTC midnight on
    January 1, 1970, in the proleptic Gregorian calendar which extends the Gregorian calendar backwards to year one.
    All minutes are 60 seconds long. Leap seconds are "smeared" so that no leap second table is needed for
    interpretation, using a [24-hour linear smear](https://developers.google.com/time/smear). The range is from
    0001-01-01T00:00:00Z to 9999-12-31T23:59:59.999999999Z. By restricting to that range, we ensure that we can
    convert to and from [RFC 3339](https://www.ietf.org/rfc/rfc3339.txt) date strings. # Examples Example 1: Compute
    Timestamp from POSIX `time()`. Timestamp timestamp; timestamp.set_seconds(time(NULL)); timestamp.set_nanos(0);
    Example 2: Compute Timestamp from POSIX `gettimeofday()`. struct timeval tv; gettimeofday(&tv, NULL); Timestamp
    timestamp; timestamp.set_seconds(tv.tv_sec); timestamp.set_nanos(tv.tv_usec * 1000); Example 3: Compute Timestamp
    from Win32 `GetSystemTimeAsFileTime()`. FILETIME ft; GetSystemTimeAsFileTime(&ft); UINT64 ticks =
    (((UINT64)ft.dwHighDateTime) << 32) | ft.dwLowDateTime; // A Windows tick is 100 nanoseconds. Windows epoch
    1601-01-01T00:00:00Z // is 11644473600 seconds before Unix epoch 1970-01-01T00:00:00Z. Timestamp timestamp;
    timestamp.set_seconds((INT64) ((ticks / 10000000) - 11644473600LL)); timestamp.set_nanos((INT32) ((ticks %
    10000000) * 100)); Example 4: Compute Timestamp from Java `System.currentTimeMillis()`. long millis =
    System.currentTimeMillis(); Timestamp timestamp = Timestamp.newBuilder().setSeconds(millis / 1000) .setNanos((int)
    ((millis % 1000) * 1000000)).build(); Example 5: Compute Timestamp from Java `Instant.now()`. Instant now =
    Instant.now(); Timestamp timestamp = Timestamp.newBuilder().setSeconds(now.getEpochSecond())
    .setNanos(now.getNano()).build(); Example 6: Compute Timestamp from current time in Python. timestamp =
    Timestamp() timestamp.GetCurrentTime() # JSON Mapping In JSON format, the Timestamp type is encoded as a string in
    the [RFC 3339](https://www.ietf.org/rfc/rfc3339.txt) format. That is, the format is
    "{year}-{month}-{day}T{hour}:{min}:{sec}[.{frac_sec}]Z" where {year} is always expressed using four digits while
    {month}, {day}, {hour}, {min}, and {sec} are zero-padded to two digits each. The fractional seconds, which can go
    up to 9 digits (i.e. up to 1 nanosecond resolution), are optional. The "Z" suffix indicates the timezone ("UTC");
    the timezone is required. A proto3 JSON serializer should always use UTC (as indicated by "Z") when printing the
    Timestamp type and a proto3 JSON parser should be able to accept both UTC and other timezones (as indicated by an
    offset). For example, "2017-01-15T01:30:15.01Z" encodes 15.01 seconds past 01:30 UTC on January 15, 2017. In
    JavaScript, one can convert a Date object to this format using the standard
    [toISOString()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date/toISOString)
    method. In Python, a standard `datetime.datetime` object can be converted to this format using
    [`strftime`](https://docs.python.org/2/library/time.html#time.strftime) with the time format spec
    '%Y-%m-%dT%H:%M:%S.%fZ'. Likewise, in Java, one can use the Joda Time's [`ISODateTimeFormat.dateTime()`](
    http://www.joda.org/joda-time/apidocs/org/joda/time/format/ISODateTimeFormat.html#dateTime%2D%2D ) to obtain a
    formatter capable of generating timestamps in this format.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = TIMESTAMP["Timestamp"]
    class_class_curie: ClassVar[str] = "timestamp:Timestamp"
    class_name: ClassVar[str] = "Timestamp"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Timestamp

    nanos: Optional[int] = None
    seconds: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.nanos is not None and not isinstance(self.nanos, int):
            self.nanos = int(self.nanos)

        if self.seconds is not None and not isinstance(self.seconds, int):
            self.seconds = int(self.seconds)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Expression(YAMLRoot):
    """
    The Expression class is designed to enable descriptions based on a specified nomenclature or syntax for
    representing an object. Common examples of expressions for the description of molecular variation include the HGVS
    and ISCN nomenclatures.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRSATILE["Expression"]
    class_class_curie: ClassVar[str] = "vrsatile:Expression"
    class_name: ClassVar[str] = "Expression"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Expression

    syntax: str = None
    value: str = None
    version: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.syntax):
            self.MissingRequiredField("syntax")
        if not isinstance(self.syntax, str):
            self.syntax = str(self.syntax)

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, str):
            self.value = str(self.value)

        if self.version is not None and not isinstance(self.version, str):
            self.version = str(self.version)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Extension(YAMLRoot):
    """
    The Extension class provides a means to extend descriptions with other attributes unique to a content provider.
    These extensions are not expected to be natively understood by all users, but may be used for pre-negotiated
    exchange of message attributes when needed.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRSATILE["Extension"]
    class_class_curie: ClassVar[str] = "vrsatile:Extension"
    class_name: ClassVar[str] = "Extension"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Extension

    name: str = None
    value: Union[str, list[str]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.name):
            self.MissingRequiredField("name")
        if not isinstance(self.name, str):
            self.name = str(self.name)

        if self._is_empty(self.value):
            self.MissingRequiredField("value")
        if not isinstance(self.value, list):
            self.value = [self.value] if self.value is not None else []
        self.value = [v if isinstance(v, str) else str(v) for v in self.value]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class GeneDescriptor(YAMLRoot):
    """
    This element represents an identifier for a gene, using the Gene Descriptor from the VRSATILE Framework. Gene
    Descriptors can be used to transmit the information that the gene is thought to play a causative role in the
    disease phenotypes being described in cases where the exact variant cannot be transmitted, either for privacy
    reasons or because it is unknown.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRSATILE["GeneDescriptor"]
    class_class_curie: ClassVar[str] = "vrsatile:GeneDescriptor"
    class_name: ClassVar[str] = "GeneDescriptor"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.GeneDescriptor

    symbol: str = None
    valueId: str = None
    alternateIds: Optional[Union[str, list[str]]] = empty_list()
    alternateSymbols: Optional[Union[str, list[str]]] = empty_list()
    description: Optional[str] = None
    xrefs: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.symbol):
            self.MissingRequiredField("symbol")
        if not isinstance(self.symbol, str):
            self.symbol = str(self.symbol)

        if self._is_empty(self.valueId):
            self.MissingRequiredField("valueId")
        if not isinstance(self.valueId, str):
            self.valueId = str(self.valueId)

        if not isinstance(self.alternateIds, list):
            self.alternateIds = [self.alternateIds] if self.alternateIds is not None else []
        self.alternateIds = [v if isinstance(v, str) else str(v) for v in self.alternateIds]

        if not isinstance(self.alternateSymbols, list):
            self.alternateSymbols = [self.alternateSymbols] if self.alternateSymbols is not None else []
        self.alternateSymbols = [v if isinstance(v, str) else str(v) for v in self.alternateSymbols]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        if not isinstance(self.xrefs, list):
            self.xrefs = [self.xrefs] if self.xrefs is not None else []
        self.xrefs = [v if isinstance(v, str) else str(v) for v in self.xrefs]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VariationDescriptor(YAMLRoot):
    """
    Variation Descriptors are part of the VRSATILE framework, a set of conventions extending the GA4GH Variation
    Representation Specification (VRS). Descriptors allow for the complemetary use of human-readable labels,
    descriptions, alternate contexts, and identifier cross-references alongside the precise computable representation
    of variation concepts provided by VRS.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRSATILE["VariationDescriptor"]
    class_class_curie: ClassVar[str] = "vrsatile:VariationDescriptor"
    class_name: ClassVar[str] = "VariationDescriptor"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VariationDescriptor

    id: str = None
    allelicState: Optional[Union[dict, OntologyClass]] = None
    alternateLabels: Optional[Union[str, list[str]]] = empty_list()
    description: Optional[str] = None
    expressions: Optional[Union[Union[dict, Expression], list[Union[dict, Expression]]]] = empty_list()
    extensions: Optional[Union[Union[dict, Extension], list[Union[dict, Extension]]]] = empty_list()
    geneContext: Optional[Union[dict, GeneDescriptor]] = None
    label: Optional[str] = None
    moleculeContext: Optional[Union[str, "MoleculeContext"]] = None
    structuralType: Optional[Union[dict, OntologyClass]] = None
    variation: Optional[Union[dict, "Variation"]] = None
    vcfRecord: Optional[Union[dict, "VcfRecord"]] = None
    vrsRefAlleleSeq: Optional[str] = None
    xrefs: Optional[Union[str, list[str]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.id):
            self.MissingRequiredField("id")
        if not isinstance(self.id, str):
            self.id = str(self.id)

        if self.allelicState is not None and not isinstance(self.allelicState, OntologyClass):
            self.allelicState = OntologyClass(**as_dict(self.allelicState))

        if not isinstance(self.alternateLabels, list):
            self.alternateLabels = [self.alternateLabels] if self.alternateLabels is not None else []
        self.alternateLabels = [v if isinstance(v, str) else str(v) for v in self.alternateLabels]

        if self.description is not None and not isinstance(self.description, str):
            self.description = str(self.description)

        self._normalize_inlined_as_list(slot_name="expressions", slot_type=Expression, key_name="syntax", keyed=False)

        self._normalize_inlined_as_list(slot_name="extensions", slot_type=Extension, key_name="name", keyed=False)

        if self.geneContext is not None and not isinstance(self.geneContext, GeneDescriptor):
            self.geneContext = GeneDescriptor(**as_dict(self.geneContext))

        if self.label is not None and not isinstance(self.label, str):
            self.label = str(self.label)

        if self.moleculeContext is not None and not isinstance(self.moleculeContext, MoleculeContext):
            self.moleculeContext = MoleculeContext(self.moleculeContext)

        if self.structuralType is not None and not isinstance(self.structuralType, OntologyClass):
            self.structuralType = OntologyClass(**as_dict(self.structuralType))

        if self.variation is not None and not isinstance(self.variation, Variation):
            self.variation = Variation(**as_dict(self.variation))

        if self.vcfRecord is not None and not isinstance(self.vcfRecord, VcfRecord):
            self.vcfRecord = VcfRecord(**as_dict(self.vcfRecord))

        if self.vrsRefAlleleSeq is not None and not isinstance(self.vrsRefAlleleSeq, str):
            self.vrsRefAlleleSeq = str(self.vrsRefAlleleSeq)

        if not isinstance(self.xrefs, list):
            self.xrefs = [self.xrefs] if self.xrefs is not None else []
        self.xrefs = [v if isinstance(v, str) else str(v) for v in self.xrefs]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VcfRecord(YAMLRoot):
    """
    This element is used to describe variants using the Variant Call Format, which is in near universal use for exome,
    genome, and other Next-Generation-Sequencing-based variant calling. It is an appropriate option to use for
    variants reported according to their chromosomal location as derived from a VCF file.
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRSATILE["VcfRecord"]
    class_class_curie: ClassVar[str] = "vrsatile:VcfRecord"
    class_name: ClassVar[str] = "VcfRecord"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VcfRecord

    alt: str = None
    chrom: str = None
    genomeAssembly: str = None
    pos: int = None
    ref: str = None
    filter: Optional[str] = None
    id: Optional[str] = None
    info: Optional[str] = None
    qual: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self._is_empty(self.alt):
            self.MissingRequiredField("alt")
        if not isinstance(self.alt, str):
            self.alt = str(self.alt)

        if self._is_empty(self.chrom):
            self.MissingRequiredField("chrom")
        if not isinstance(self.chrom, str):
            self.chrom = str(self.chrom)

        if self._is_empty(self.genomeAssembly):
            self.MissingRequiredField("genomeAssembly")
        if not isinstance(self.genomeAssembly, str):
            self.genomeAssembly = str(self.genomeAssembly)

        if self._is_empty(self.pos):
            self.MissingRequiredField("pos")
        if not isinstance(self.pos, int):
            self.pos = int(self.pos)

        if self._is_empty(self.ref):
            self.MissingRequiredField("ref")
        if not isinstance(self.ref, str):
            self.ref = str(self.ref)

        if self.filter is not None and not isinstance(self.filter, str):
            self.filter = str(self.filter)

        if self.id is not None and not isinstance(self.id, str):
            self.id = str(self.id)

        if self.info is not None and not isinstance(self.info, str):
            self.info = str(self.info)

        if self.qual is not None and not isinstance(self.qual, str):
            self.qual = str(self.qual)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Any(YAMLRoot):
    """
    `Any` contains an arbitrary serialized protocol buffer message along with a URL that describes the type of the
    serialized message. Protobuf library provides support to pack/unpack Any values in the form of utility functions
    or additional generated methods of the Any type. Example 1: Pack and unpack a message in C++. Foo foo = ...; Any
    any; any.PackFrom(foo); ... if (any.UnpackTo(&foo)) { ... } Example 2: Pack and unpack a message in Java. Foo foo
    = ...; Any any = Any.pack(foo); ... if (any.is(Foo.class)) { foo = any.unpack(Foo.class); } Example 3: Pack and
    unpack a message in Python. foo = Foo(...) any = Any() any.Pack(foo) ... if any.Is(Foo.DESCRIPTOR):
    any.Unpack(foo) ... Example 4: Pack and unpack a message in Go foo := &pb.Foo{...} any, err := anypb.New(foo) if
    err != nil { ... } ... foo := &pb.Foo{} if err := any.UnmarshalTo(foo); err != nil { ... } The pack methods
    provided by protobuf library will by default use 'type.googleapis.com/full.type.name' as the type URL and the
    unpack methods only use the fully qualified type name after the last '/' in the type URL, for example
    "foo.bar.com/x/y.z" will yield type name "y.z". JSON ==== The JSON representation of an `Any` value uses the
    regular representation of the deserialized, embedded message, with an additional field `@type` which contains the
    type URL. Example: package google.profile; message Person { string first_name = 1; string last_name = 2; } {
    "@type": "type.googleapis.com/google.profile.Person", "firstName": <string>, "lastName": <string> } If the
    embedded message type is well-known and has a custom JSON representation, that representation will be embedded
    adding a field `value` which holds the custom JSON in addition to the `@type` field. Example (for message
    [google.protobuf.Duration][]): { "@type": "type.googleapis.com/google.protobuf.Duration", "value": "1.212s" }
    """
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = ANY_NS["Any"]
    class_class_curie: ClassVar[str] = "any:Any"
    class_name: ClassVar[str] = "Any"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Any

    typeUrl: Optional[str] = None
    value: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.typeUrl is not None and not isinstance(self.typeUrl, str):
            self.typeUrl = str(self.typeUrl)

        if self.value is not None and not isinstance(self.value, str):
            self.value = str(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Abundance(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Abundance"]
    class_class_curie: ClassVar[str] = "vrs:Abundance"
    class_name: ClassVar[str] = "Abundance"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Abundance

    copyNumber: Optional[Union[dict, "CopyNumber"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.copyNumber is not None and not isinstance(self.copyNumber, CopyNumber):
            self.copyNumber = CopyNumber(**as_dict(self.copyNumber))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Allele(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Allele"]
    class_class_curie: ClassVar[str] = "vrs:Allele"
    class_name: ClassVar[str] = "Allele"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Allele

    Id: Optional[str] = None
    chromosomeLocation: Optional[Union[dict, "ChromosomeLocation"]] = None
    curie: Optional[str] = None
    derivedSequenceExpression: Optional[Union[dict, "DerivedSequenceExpression"]] = None
    literalSequenceExpression: Optional[Union[dict, "LiteralSequenceExpression"]] = None
    repeatedSequenceExpression: Optional[Union[dict, "RepeatedSequenceExpression"]] = None
    sequenceLocation: Optional[Union[dict, "SequenceLocation"]] = None
    sequenceState: Optional[Union[dict, "SequenceState"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if self.chromosomeLocation is not None and not isinstance(self.chromosomeLocation, ChromosomeLocation):
            self.chromosomeLocation = ChromosomeLocation(**as_dict(self.chromosomeLocation))

        if self.curie is not None and not isinstance(self.curie, str):
            self.curie = str(self.curie)

        if self.derivedSequenceExpression is not None and not isinstance(self.derivedSequenceExpression, DerivedSequenceExpression):
            self.derivedSequenceExpression = DerivedSequenceExpression(**as_dict(self.derivedSequenceExpression))

        if self.literalSequenceExpression is not None and not isinstance(self.literalSequenceExpression, LiteralSequenceExpression):
            self.literalSequenceExpression = LiteralSequenceExpression(**as_dict(self.literalSequenceExpression))

        if self.repeatedSequenceExpression is not None and not isinstance(self.repeatedSequenceExpression, RepeatedSequenceExpression):
            self.repeatedSequenceExpression = RepeatedSequenceExpression(**as_dict(self.repeatedSequenceExpression))

        if self.sequenceLocation is not None and not isinstance(self.sequenceLocation, SequenceLocation):
            self.sequenceLocation = SequenceLocation(**as_dict(self.sequenceLocation))

        if self.sequenceState is not None and not isinstance(self.sequenceState, SequenceState):
            self.sequenceState = SequenceState(**as_dict(self.sequenceState))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class ChromosomeLocation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["ChromosomeLocation"]
    class_class_curie: ClassVar[str] = "vrs:ChromosomeLocation"
    class_name: ClassVar[str] = "ChromosomeLocation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.ChromosomeLocation

    Id: Optional[str] = None
    chr: Optional[str] = None
    interval: Optional[Union[dict, "CytobandInterval"]] = None
    speciesId: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if self.chr is not None and not isinstance(self.chr, str):
            self.chr = str(self.chr)

        if self.interval is not None and not isinstance(self.interval, CytobandInterval):
            self.interval = CytobandInterval(**as_dict(self.interval))

        if self.speciesId is not None and not isinstance(self.speciesId, str):
            self.speciesId = str(self.speciesId)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CopyNumber(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["CopyNumber"]
    class_class_curie: ClassVar[str] = "vrs:CopyNumber"
    class_name: ClassVar[str] = "CopyNumber"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.CopyNumber

    Id: Optional[str] = None
    allele: Optional[Union[dict, Allele]] = None
    curie: Optional[str] = None
    definiteRange: Optional[Union[dict, "DefiniteRange"]] = None
    derivedSequenceExpression: Optional[Union[dict, "DerivedSequenceExpression"]] = None
    gene: Optional[Union[dict, "Gene"]] = None
    haplotype: Optional[Union[dict, "Haplotype"]] = None
    indefiniteRange: Optional[Union[dict, "IndefiniteRange"]] = None
    literalSequenceExpression: Optional[Union[dict, "LiteralSequenceExpression"]] = None
    number: Optional[Union[dict, "Number"]] = None
    repeatedSequenceExpression: Optional[Union[dict, "RepeatedSequenceExpression"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if self.allele is not None and not isinstance(self.allele, Allele):
            self.allele = Allele(**as_dict(self.allele))

        if self.curie is not None and not isinstance(self.curie, str):
            self.curie = str(self.curie)

        if self.definiteRange is not None and not isinstance(self.definiteRange, DefiniteRange):
            self.definiteRange = DefiniteRange(**as_dict(self.definiteRange))

        if self.derivedSequenceExpression is not None and not isinstance(self.derivedSequenceExpression, DerivedSequenceExpression):
            self.derivedSequenceExpression = DerivedSequenceExpression(**as_dict(self.derivedSequenceExpression))

        if self.gene is not None and not isinstance(self.gene, Gene):
            self.gene = Gene(**as_dict(self.gene))

        if self.haplotype is not None and not isinstance(self.haplotype, Haplotype):
            self.haplotype = Haplotype(**as_dict(self.haplotype))

        if self.indefiniteRange is not None and not isinstance(self.indefiniteRange, IndefiniteRange):
            self.indefiniteRange = IndefiniteRange(**as_dict(self.indefiniteRange))

        if self.literalSequenceExpression is not None and not isinstance(self.literalSequenceExpression, LiteralSequenceExpression):
            self.literalSequenceExpression = LiteralSequenceExpression(**as_dict(self.literalSequenceExpression))

        if self.number is not None and not isinstance(self.number, Number):
            self.number = Number(**as_dict(self.number))

        if self.repeatedSequenceExpression is not None and not isinstance(self.repeatedSequenceExpression, RepeatedSequenceExpression):
            self.repeatedSequenceExpression = RepeatedSequenceExpression(**as_dict(self.repeatedSequenceExpression))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class CytobandInterval(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["CytobandInterval"]
    class_class_curie: ClassVar[str] = "vrs:CytobandInterval"
    class_name: ClassVar[str] = "CytobandInterval"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.CytobandInterval

    end: Optional[str] = None
    start: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.end is not None and not isinstance(self.end, str):
            self.end = str(self.end)

        if self.start is not None and not isinstance(self.start, str):
            self.start = str(self.start)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DefiniteRange(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["DefiniteRange"]
    class_class_curie: ClassVar[str] = "vrs:DefiniteRange"
    class_name: ClassVar[str] = "DefiniteRange"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.DefiniteRange

    max: Optional[int] = None
    min: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.max is not None and not isinstance(self.max, int):
            self.max = int(self.max)

        if self.min is not None and not isinstance(self.min, int):
            self.min = int(self.min)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class DerivedSequenceExpression(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["DerivedSequenceExpression"]
    class_class_curie: ClassVar[str] = "vrs:DerivedSequenceExpression"
    class_name: ClassVar[str] = "DerivedSequenceExpression"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.DerivedSequenceExpression

    location: Optional[Union[dict, "SequenceLocation"]] = None
    reverseComplement: Optional[Union[bool, Bool]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.location is not None and not isinstance(self.location, SequenceLocation):
            self.location = SequenceLocation(**as_dict(self.location))

        if self.reverseComplement is not None and not isinstance(self.reverseComplement, Bool):
            self.reverseComplement = Bool(self.reverseComplement)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Feature(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Feature"]
    class_class_curie: ClassVar[str] = "vrs:Feature"
    class_name: ClassVar[str] = "Feature"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Feature

    gene: Optional[Union[dict, "Gene"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.gene is not None and not isinstance(self.gene, Gene):
            self.gene = Gene(**as_dict(self.gene))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Gene(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Gene"]
    class_class_curie: ClassVar[str] = "vrs:Gene"
    class_name: ClassVar[str] = "Gene"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Gene

    geneId: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.geneId is not None and not isinstance(self.geneId, str):
            self.geneId = str(self.geneId)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Haplotype(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Haplotype"]
    class_class_curie: ClassVar[str] = "vrs:Haplotype"
    class_name: ClassVar[str] = "Haplotype"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Haplotype

    Id: Optional[str] = None
    members: Optional[Union[Union[dict, "HaplotypeMember"], list[Union[dict, "HaplotypeMember"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if not isinstance(self.members, list):
            self.members = [self.members] if self.members is not None else []
        self.members = [v if isinstance(v, HaplotypeMember) else HaplotypeMember(**as_dict(v)) for v in self.members]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class HaplotypeMember(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["HaplotypeMember"]
    class_class_curie: ClassVar[str] = "vrs:HaplotypeMember"
    class_name: ClassVar[str] = "HaplotypeMember"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.HaplotypeMember

    allele: Optional[Union[dict, Allele]] = None
    curie: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.allele is not None and not isinstance(self.allele, Allele):
            self.allele = Allele(**as_dict(self.allele))

        if self.curie is not None and not isinstance(self.curie, str):
            self.curie = str(self.curie)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class IndefiniteRange(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["IndefiniteRange"]
    class_class_curie: ClassVar[str] = "vrs:IndefiniteRange"
    class_name: ClassVar[str] = "IndefiniteRange"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.IndefiniteRange

    comparator: Optional[str] = None
    value: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.comparator is not None and not isinstance(self.comparator, str):
            self.comparator = str(self.comparator)

        if self.value is not None and not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class LiteralSequenceExpression(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["LiteralSequenceExpression"]
    class_class_curie: ClassVar[str] = "vrs:LiteralSequenceExpression"
    class_name: ClassVar[str] = "LiteralSequenceExpression"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.LiteralSequenceExpression

    sequence: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Location(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Location"]
    class_class_curie: ClassVar[str] = "vrs:Location"
    class_name: ClassVar[str] = "Location"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Location

    chromosomeLocation: Optional[Union[dict, ChromosomeLocation]] = None
    sequenceLocation: Optional[Union[dict, "SequenceLocation"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.chromosomeLocation is not None and not isinstance(self.chromosomeLocation, ChromosomeLocation):
            self.chromosomeLocation = ChromosomeLocation(**as_dict(self.chromosomeLocation))

        if self.sequenceLocation is not None and not isinstance(self.sequenceLocation, SequenceLocation):
            self.sequenceLocation = SequenceLocation(**as_dict(self.sequenceLocation))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class MolecularVariation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["MolecularVariation"]
    class_class_curie: ClassVar[str] = "vrs:MolecularVariation"
    class_name: ClassVar[str] = "MolecularVariation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.MolecularVariation

    allele: Optional[Union[dict, Allele]] = None
    haplotype: Optional[Union[dict, Haplotype]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.allele is not None and not isinstance(self.allele, Allele):
            self.allele = Allele(**as_dict(self.allele))

        if self.haplotype is not None and not isinstance(self.haplotype, Haplotype):
            self.haplotype = Haplotype(**as_dict(self.haplotype))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Number(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Number"]
    class_class_curie: ClassVar[str] = "vrs:Number"
    class_name: ClassVar[str] = "Number"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Number

    value: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.value is not None and not isinstance(self.value, int):
            self.value = int(self.value)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class RepeatedSequenceExpression(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["RepeatedSequenceExpression"]
    class_class_curie: ClassVar[str] = "vrs:RepeatedSequenceExpression"
    class_name: ClassVar[str] = "RepeatedSequenceExpression"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.RepeatedSequenceExpression

    definiteRange: Optional[Union[dict, DefiniteRange]] = None
    derivedSequenceExpression: Optional[Union[dict, DerivedSequenceExpression]] = None
    indefiniteRange: Optional[Union[dict, IndefiniteRange]] = None
    literalSequenceExpression: Optional[Union[dict, LiteralSequenceExpression]] = None
    number: Optional[Union[dict, Number]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.definiteRange is not None and not isinstance(self.definiteRange, DefiniteRange):
            self.definiteRange = DefiniteRange(**as_dict(self.definiteRange))

        if self.derivedSequenceExpression is not None and not isinstance(self.derivedSequenceExpression, DerivedSequenceExpression):
            self.derivedSequenceExpression = DerivedSequenceExpression(**as_dict(self.derivedSequenceExpression))

        if self.indefiniteRange is not None and not isinstance(self.indefiniteRange, IndefiniteRange):
            self.indefiniteRange = IndefiniteRange(**as_dict(self.indefiniteRange))

        if self.literalSequenceExpression is not None and not isinstance(self.literalSequenceExpression, LiteralSequenceExpression):
            self.literalSequenceExpression = LiteralSequenceExpression(**as_dict(self.literalSequenceExpression))

        if self.number is not None and not isinstance(self.number, Number):
            self.number = Number(**as_dict(self.number))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceExpression(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SequenceExpression"]
    class_class_curie: ClassVar[str] = "vrs:SequenceExpression"
    class_name: ClassVar[str] = "SequenceExpression"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SequenceExpression

    derivedSequenceExpression: Optional[Union[dict, DerivedSequenceExpression]] = None
    literalSequenceExpression: Optional[Union[dict, LiteralSequenceExpression]] = None
    repeatedSequenceExpression: Optional[Union[dict, RepeatedSequenceExpression]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.derivedSequenceExpression is not None and not isinstance(self.derivedSequenceExpression, DerivedSequenceExpression):
            self.derivedSequenceExpression = DerivedSequenceExpression(**as_dict(self.derivedSequenceExpression))

        if self.literalSequenceExpression is not None and not isinstance(self.literalSequenceExpression, LiteralSequenceExpression):
            self.literalSequenceExpression = LiteralSequenceExpression(**as_dict(self.literalSequenceExpression))

        if self.repeatedSequenceExpression is not None and not isinstance(self.repeatedSequenceExpression, RepeatedSequenceExpression):
            self.repeatedSequenceExpression = RepeatedSequenceExpression(**as_dict(self.repeatedSequenceExpression))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceInterval(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SequenceInterval"]
    class_class_curie: ClassVar[str] = "vrs:SequenceInterval"
    class_name: ClassVar[str] = "SequenceInterval"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SequenceInterval

    endDefiniteRange: Optional[Union[dict, DefiniteRange]] = None
    endIndefiniteRange: Optional[Union[dict, IndefiniteRange]] = None
    endNumber: Optional[Union[dict, Number]] = None
    startDefiniteRange: Optional[Union[dict, DefiniteRange]] = None
    startIndefiniteRange: Optional[Union[dict, IndefiniteRange]] = None
    startNumber: Optional[Union[dict, Number]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.endDefiniteRange is not None and not isinstance(self.endDefiniteRange, DefiniteRange):
            self.endDefiniteRange = DefiniteRange(**as_dict(self.endDefiniteRange))

        if self.endIndefiniteRange is not None and not isinstance(self.endIndefiniteRange, IndefiniteRange):
            self.endIndefiniteRange = IndefiniteRange(**as_dict(self.endIndefiniteRange))

        if self.endNumber is not None and not isinstance(self.endNumber, Number):
            self.endNumber = Number(**as_dict(self.endNumber))

        if self.startDefiniteRange is not None and not isinstance(self.startDefiniteRange, DefiniteRange):
            self.startDefiniteRange = DefiniteRange(**as_dict(self.startDefiniteRange))

        if self.startIndefiniteRange is not None and not isinstance(self.startIndefiniteRange, IndefiniteRange):
            self.startIndefiniteRange = IndefiniteRange(**as_dict(self.startIndefiniteRange))

        if self.startNumber is not None and not isinstance(self.startNumber, Number):
            self.startNumber = Number(**as_dict(self.startNumber))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceLocation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SequenceLocation"]
    class_class_curie: ClassVar[str] = "vrs:SequenceLocation"
    class_name: ClassVar[str] = "SequenceLocation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SequenceLocation

    Id: Optional[str] = None
    sequenceId: Optional[str] = None
    sequenceInterval: Optional[Union[dict, SequenceInterval]] = None
    simpleInterval: Optional[Union[dict, "SimpleInterval"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if self.sequenceId is not None and not isinstance(self.sequenceId, str):
            self.sequenceId = str(self.sequenceId)

        if self.sequenceInterval is not None and not isinstance(self.sequenceInterval, SequenceInterval):
            self.sequenceInterval = SequenceInterval(**as_dict(self.sequenceInterval))

        if self.simpleInterval is not None and not isinstance(self.simpleInterval, SimpleInterval):
            self.simpleInterval = SimpleInterval(**as_dict(self.simpleInterval))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SequenceState(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SequenceState"]
    class_class_curie: ClassVar[str] = "vrs:SequenceState"
    class_name: ClassVar[str] = "SequenceState"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SequenceState

    sequence: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.sequence is not None and not isinstance(self.sequence, str):
            self.sequence = str(self.sequence)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SimpleInterval(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SimpleInterval"]
    class_class_curie: ClassVar[str] = "vrs:SimpleInterval"
    class_name: ClassVar[str] = "SimpleInterval"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SimpleInterval

    end: Optional[int] = None
    start: Optional[int] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.end is not None and not isinstance(self.end, int):
            self.end = int(self.end)

        if self.start is not None and not isinstance(self.start, int):
            self.start = int(self.start)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class SystemicVariation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["SystemicVariation"]
    class_class_curie: ClassVar[str] = "vrs:SystemicVariation"
    class_name: ClassVar[str] = "SystemicVariation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.SystemicVariation

    copyNumber: Optional[Union[dict, CopyNumber]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.copyNumber is not None and not isinstance(self.copyNumber, CopyNumber):
            self.copyNumber = CopyNumber(**as_dict(self.copyNumber))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Text(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Text"]
    class_class_curie: ClassVar[str] = "vrs:Text"
    class_name: ClassVar[str] = "Text"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Text

    Id: Optional[str] = None
    definition: Optional[str] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if self.definition is not None and not isinstance(self.definition, str):
            self.definition = str(self.definition)

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class UtilityVariation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["UtilityVariation"]
    class_class_curie: ClassVar[str] = "vrs:UtilityVariation"
    class_name: ClassVar[str] = "UtilityVariation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.UtilityVariation

    text: Optional[Union[dict, Text]] = None
    variationSet: Optional[Union[dict, "VariationSet"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.text is not None and not isinstance(self.text, Text):
            self.text = Text(**as_dict(self.text))

        if self.variationSet is not None and not isinstance(self.variationSet, VariationSet):
            self.variationSet = VariationSet(**as_dict(self.variationSet))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class Variation(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["Variation"]
    class_class_curie: ClassVar[str] = "vrs:Variation"
    class_name: ClassVar[str] = "Variation"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.Variation

    allele: Optional[Union[dict, Allele]] = None
    copyNumber: Optional[Union[dict, CopyNumber]] = None
    haplotype: Optional[Union[dict, Haplotype]] = None
    text: Optional[Union[dict, Text]] = None
    variationSet: Optional[Union[dict, "VariationSet"]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.allele is not None and not isinstance(self.allele, Allele):
            self.allele = Allele(**as_dict(self.allele))

        if self.copyNumber is not None and not isinstance(self.copyNumber, CopyNumber):
            self.copyNumber = CopyNumber(**as_dict(self.copyNumber))

        if self.haplotype is not None and not isinstance(self.haplotype, Haplotype):
            self.haplotype = Haplotype(**as_dict(self.haplotype))

        if self.text is not None and not isinstance(self.text, Text):
            self.text = Text(**as_dict(self.text))

        if self.variationSet is not None and not isinstance(self.variationSet, VariationSet):
            self.variationSet = VariationSet(**as_dict(self.variationSet))

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VariationSet(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["VariationSet"]
    class_class_curie: ClassVar[str] = "vrs:VariationSet"
    class_name: ClassVar[str] = "VariationSet"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VariationSet

    Id: Optional[str] = None
    members: Optional[Union[Union[dict, "VariationSetMember"], list[Union[dict, "VariationSetMember"]]]] = empty_list()

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.Id is not None and not isinstance(self.Id, str):
            self.Id = str(self.Id)

        if not isinstance(self.members, list):
            self.members = [self.members] if self.members is not None else []
        self.members = [v if isinstance(v, VariationSetMember) else VariationSetMember(**as_dict(v)) for v in self.members]

        super().__post_init__(**kwargs)


@dataclass(repr=False)
class VariationSetMember(YAMLRoot):
    _inherited_slots: ClassVar[list[str]] = []

    class_class_uri: ClassVar[URIRef] = VRS["VariationSetMember"]
    class_class_curie: ClassVar[str] = "vrs:VariationSetMember"
    class_name: ClassVar[str] = "VariationSetMember"
    class_model_uri: ClassVar[URIRef] = PHENOPACKETS.VariationSetMember

    allele: Optional[Union[dict, Allele]] = None
    copyNumber: Optional[Union[dict, CopyNumber]] = None
    curie: Optional[str] = None
    haplotype: Optional[Union[dict, Haplotype]] = None
    text: Optional[Union[dict, Text]] = None
    variationSet: Optional[Union[dict, VariationSet]] = None

    def __post_init__(self, *_: str, **kwargs: Any):
        if self.allele is not None and not isinstance(self.allele, Allele):
            self.allele = Allele(**as_dict(self.allele))

        if self.copyNumber is not None and not isinstance(self.copyNumber, CopyNumber):
            self.copyNumber = CopyNumber(**as_dict(self.copyNumber))

        if self.curie is not None and not isinstance(self.curie, str):
            self.curie = str(self.curie)

        if self.haplotype is not None and not isinstance(self.haplotype, Haplotype):
            self.haplotype = Haplotype(**as_dict(self.haplotype))

        if self.text is not None and not isinstance(self.text, Text):
            self.text = Text(**as_dict(self.text))

        if self.variationSet is not None and not isinstance(self.variationSet, VariationSet):
            self.variationSet = VariationSet(**as_dict(self.variationSet))

        super().__post_init__(**kwargs)


# Enumerations
class MondoDiseaseTerms(EnumDefinitionImpl):
    """
    Mondo Disease Ontology provides a comprehensive logically structured ontology of diseases that integrates multiple
    other disease ontologies.
    """
    _defn = EnumDefinition(
        name="MondoDiseaseTerms",
        description="""Mondo Disease Ontology provides a comprehensive logically structured ontology of diseases that integrates multiple other disease ontologies.""",
    )

class NCITDiseaseTerms(EnumDefinitionImpl):
    """
    All disease terms from the NCI Thesaurus
    """
    _defn = EnumDefinition(
        name="NCITDiseaseTerms",
        description="All disease terms from the NCI Thesaurus",
    )

class NCITNeoplasmTerms(EnumDefinitionImpl):
    """
    All neoplasm terms from the NCI Thesaurus
    """
    _defn = EnumDefinition(
        name="NCITNeoplasmTerms",
        description="All neoplasm terms from the NCI Thesaurus",
    )

class HPOAbnormalityTerms(EnumDefinitionImpl):
    """
    The Human Phenotype Ontology (HPO) provides a comprehensive logical standard to describe and computationally
    analyze phenotypic abnormalities found in human disease.
    """
    _defn = EnumDefinition(
        name="HPOAbnormalityTerms",
        description="""The Human Phenotype Ontology (HPO) provides a comprehensive logical standard to describe and computationally analyze phenotypic abnormalities found in human disease.""",
    )

class UberonAnatomicalEntityTerms(EnumDefinitionImpl):
    """
    UBERON is an integrated cross-species ontology with classes representing a variety of anatomical entities.
    """
    _defn = EnumDefinition(
        name="UberonAnatomicalEntityTerms",
        description="""UBERON is an integrated cross-species ontology with classes representing a variety of anatomical entities.""",
    )

class HGNCGeneTerms(EnumDefinitionImpl):
    """
    The HUGO Gene Nomenclature Committee (HGNC) provides standard names, symbols, and IDs for human genes.
    """
    _defn = EnumDefinition(
        name="HGNCGeneTerms",
        description="""The HUGO Gene Nomenclature Committee (HGNC) provides standard names, symbols, and IDs for human genes.""",
    )

class UOUnitTerms(EnumDefinitionImpl):
    """
    The Units of measurement ontology (denoted UO) provides terms for units commonly encountered in medical data. The
    following table shows some typical examples.
    """
    _defn = EnumDefinition(
        name="UOUnitTerms",
        description="""The Units of measurement ontology (denoted UO) provides terms for units commonly encountered in medical data. The following table shows some typical examples.""",
    )

class GENOZygosityTerms(EnumDefinitionImpl):
    """
    GENO is an ontology of genotypes their more fundamental sequence components. This enum refers to the zygosity
    subset of GENO
    """
    _defn = EnumDefinition(
        name="GENOZygosityTerms",
        description="""GENO is an ontology of genotypes their more fundamental sequence components. This enum refers to the zygosity subset of GENO""",
    )

class LOINCMeasurementTerms(EnumDefinitionImpl):
    """
    Logical Observation Identifiers Names and Codes (LOINC) is a database and universal standard for identifying
    medical laboratory observations. It can be used to denote clinical assays in the Measurement element. examples:
    """
    _defn = EnumDefinition(
        name="LOINCMeasurementTerms",
        description="""Logical Observation Identifiers Names and Codes (LOINC) is a database and universal standard for identifying medical laboratory observations. It can be used to denote clinical assays in the Measurement element.    examples:""",
    )

class AcmgPathogenicityClassification(EnumDefinitionImpl):

    NOT_PROVIDED = PermissibleValue(
        text="NOT_PROVIDED",
        description="The variant has not been subject to classification")
    BENIGN = PermissibleValue(
        text="BENIGN",
        description="This variant does not cause disease")
    LIKELY_BENIGN = PermissibleValue(
        text="LIKELY_BENIGN",
        description="""This variant is not expected to have a major effect on disease. However, the scientific evidence is currently insufficient to prove this conclusively""")
    UNCERTAIN_SIGNIFICANCE = PermissibleValue(
        text="UNCERTAIN_SIGNIFICANCE",
        description="""There is not enough information at this time to support a more definitive classification of this variant""")
    LIKELY_PATHOGENIC = PermissibleValue(
        text="LIKELY_PATHOGENIC",
        description="There is a high likelihood (greater than 90% certainty) that this variant is disease-causing")
    PATHOGENIC = PermissibleValue(
        text="PATHOGENIC",
        description="This variant directly contributes to the development of disease")

    _defn = EnumDefinition(
        name="AcmgPathogenicityClassification",
    )

class InterpretationStatus(EnumDefinitionImpl):

    UNKNOWN_STATUS = PermissibleValue(
        text="UNKNOWN_STATUS",
        description="No information is available about the status")
    REJECTED = PermissibleValue(
        text="REJECTED",
        description="The variant or gene reported here is interpreted *not* to be related to the diagnosis")
    CANDIDATE = PermissibleValue(
        text="CANDIDATE",
        description="The variant or gene reported here is interpreted to *possibly* be related to the diagnosis")
    CONTRIBUTORY = PermissibleValue(
        text="CONTRIBUTORY",
        description="The variant or gene reported here is interpreted to be related to the diagnosis")
    CAUSATIVE = PermissibleValue(
        text="CAUSATIVE",
        description="The variant or gene reported here is interpreted to be causative of the diagnosis")

    _defn = EnumDefinition(
        name="InterpretationStatus",
    )

class ProgressStatus(EnumDefinitionImpl):

    UNKNOWN_PROGRESS = PermissibleValue(
        text="UNKNOWN_PROGRESS",
        description="No information is available about the diagnosis")
    IN_PROGRESS = PermissibleValue(
        text="IN_PROGRESS",
        description="""No diagnosis has been found to date but additional differential diagnostic work is in progress.""")
    COMPLETED = PermissibleValue(
        text="COMPLETED",
        description="The work on the interpretation is complete.")
    SOLVED = PermissibleValue(
        text="SOLVED",
        description="The interpretation is complete and also considered to be a definitive diagnosis")
    UNSOLVED = PermissibleValue(
        text="UNSOLVED",
        description="The interpretation is complete but no definitive diagnosis was found")

    _defn = EnumDefinition(
        name="ProgressStatus",
    )

class TherapeuticActionability(EnumDefinitionImpl):

    UNKNOWN_ACTIONABILITY = PermissibleValue(
        text="UNKNOWN_ACTIONABILITY",
        description="""There is not enough information at this time to support any therapeutic actionability for this variant""")
    NOT_ACTIONABLE = PermissibleValue(
        text="NOT_ACTIONABLE",
        description="This variant has no therapeutic actionability.")
    ACTIONABLE = PermissibleValue(
        text="ACTIONABLE",
        description="This variant is known to be therapeutically actionable.")

    _defn = EnumDefinition(
        name="TherapeuticActionability",
    )

class KaryotypicSex(EnumDefinitionImpl):
    """
    Karyotypic sex of the individual
    """
    UNKNOWN_KARYOTYPE = PermissibleValue(
        text="UNKNOWN_KARYOTYPE",
        description="Untyped or inconclusive karyotyping")
    XX = PermissibleValue(
        text="XX",
        description="Female")
    XY = PermissibleValue(
        text="XY",
        description="Male")
    XO = PermissibleValue(
        text="XO",
        description="Single X chromosome only")
    XXY = PermissibleValue(
        text="XXY",
        description="Two X and one Y chromosome")
    XXX = PermissibleValue(
        text="XXX",
        description="Three X chromosomes")
    XXYY = PermissibleValue(
        text="XXYY",
        description="Two X chromosomes and two Y chromosomes")
    XXXY = PermissibleValue(
        text="XXXY",
        description="Three X chromosomes and one Y chromosome")
    XXXX = PermissibleValue(
        text="XXXX",
        description="Four X chromosomes")
    XYY = PermissibleValue(
        text="XYY",
        description="One X and two Y chromosomes")
    OTHER_KARYOTYPE = PermissibleValue(
        text="OTHER_KARYOTYPE",
        description="None of the above types")

    _defn = EnumDefinition(
        name="KaryotypicSex",
        description="Karyotypic sex of the individual",
    )

class Sex(EnumDefinitionImpl):
    """
    Sex of an individual
    """
    UNKNOWN_SEX = PermissibleValue(
        text="UNKNOWN_SEX",
        description="Not assessed / available.")
    FEMALE = PermissibleValue(
        text="FEMALE",
        description="Female")
    MALE = PermissibleValue(
        text="MALE",
        description="Male")
    OTHER_SEX = PermissibleValue(
        text="OTHER_SEX",
        description="It is not possible, to accurately assess the applicability of MALE/FEMALE.")

    _defn = EnumDefinition(
        name="Sex",
        description="Sex of an individual",
    )

class Status(EnumDefinitionImpl):
    """
    Default = false i.e. the individual is alive. MUST be true if
    """
    UNKNOWN_STATUS = PermissibleValue(
        text="UNKNOWN_STATUS",
        description="Not assessed or not available.")
    ALIVE = PermissibleValue(
        text="ALIVE",
        description="Alive. Maps to NCIT:C37987")
    DECEASED = PermissibleValue(
        text="DECEASED",
        description="Dead. Maps to NCIT:C28554")

    _defn = EnumDefinition(
        name="Status",
        description="Default = false i.e. the individual is alive. MUST be true if",
    )

class DrugType(EnumDefinitionImpl):
    """
    A simplified version of ODHSI-DRUG_EXPOSURE
    """
    UNKNOWN_DRUG_TYPE = PermissibleValue(text="UNKNOWN_DRUG_TYPE")
    PRESCRIPTION = PermissibleValue(text="PRESCRIPTION")
    EHR_MEDICATION_LIST = PermissibleValue(text="EHR_MEDICATION_LIST")
    ADMINISTRATION_RELATED_TO_PROCEDURE = PermissibleValue(text="ADMINISTRATION_RELATED_TO_PROCEDURE")

    _defn = EnumDefinition(
        name="DrugType",
        description="A simplified version of ODHSI-DRUG_EXPOSURE",
    )

class RegimenStatus(EnumDefinitionImpl):

    UNKNOWN_STATUS = PermissibleValue(
        text="UNKNOWN_STATUS",
        description="The status of the regimen is unknown")
    STARTED = PermissibleValue(
        text="STARTED",
        description="The regimen was started")
    COMPLETED = PermissibleValue(
        text="COMPLETED",
        description="The regimen was completed")
    DISCONTINUED = PermissibleValue(
        text="DISCONTINUED",
        description="The regimen was discontinued but not completed")

    _defn = EnumDefinition(
        name="RegimenStatus",
    )

class AffectedStatus(EnumDefinitionImpl):

    MISSING = PermissibleValue(
        text="MISSING",
        description="It is unknown if the individual has the affected phenotype")
    UNAFFECTED = PermissibleValue(
        text="UNAFFECTED",
        description="The individual does not show the affected phenotype of the proband")
    AFFECTED = PermissibleValue(
        text="AFFECTED",
        description="The individual has the affected phenotype of the proband")

    _defn = EnumDefinition(
        name="AffectedStatus",
    )

class AllelicStateTerms(EnumDefinitionImpl):

    HETEROZYGOUS = PermissibleValue(
        text="HETEROZYGOUS",
        description="heterozygous",
        meaning=GENO["0000135"])
    HOMOZYGOUS = PermissibleValue(
        text="HOMOZYGOUS",
        description="homozygous",
        meaning=GENO["0000136"])
    HEMIZYGOUS = PermissibleValue(
        text="HEMIZYGOUS",
        description="hemizygous",
        meaning=GENO["0000134"])

    _defn = EnumDefinition(
        name="AllelicStateTerms",
    )

class AssaysTerms(EnumDefinitionImpl):

    CREATINE_KINASE = PermissibleValue(
        text="CREATINE_KINASE",
        description="Creatine kinase [Enzymatic activity/volume] in Serum or Plasma",
        meaning=LOINC["2157-6"])

    _defn = EnumDefinition(
        name="AssaysTerms",
    )

class GenderTerms(EnumDefinitionImpl):

    IDENTIFIES_AS_MALE = PermissibleValue(
        text="IDENTIFIES_AS_MALE",
        description="Identifies as male",
        meaning=LOINC["LA22878-5"])
    IDENTIFIES_AS_FEMALE = PermissibleValue(
        text="IDENTIFIES_AS_FEMALE",
        description="Identifies as female",
        meaning=LOINC["LA22879-3"])
    FEMALE_TO_MALE_TRANSSEXUAL = PermissibleValue(
        text="FEMALE_TO_MALE_TRANSSEXUAL",
        description="Female-to-male transsexual",
        meaning=LOINC["LA22880-1"])
    MALE_TO_FEMALE_TRANSSEXUAL = PermissibleValue(
        text="MALE_TO_FEMALE_TRANSSEXUAL",
        description="Male-to-female transsexual",
        meaning=LOINC["LA22881-9"])
    IDENTIFIES_AS_NON_CONFORMING = PermissibleValue(
        text="IDENTIFIES_AS_NON_CONFORMING",
        description="Identifies as non-conforming",
        meaning=LOINC["LA22882-7"])
    OTHER_GENDER = PermissibleValue(
        text="OTHER_GENDER",
        description="other",
        meaning=LOINC["LA46-8"])
    ASKED_BUT_UNKNOWN = PermissibleValue(
        text="ASKED_BUT_UNKNOWN",
        description="Asked but unknown",
        meaning=LOINC["LA20384-6"])

    _defn = EnumDefinition(
        name="GenderTerms",
    )

class LateralityTerms(EnumDefinitionImpl):

    RIGHT = PermissibleValue(
        text="RIGHT",
        description="Right",
        meaning=HP["0012834"])
    LEFT = PermissibleValue(
        text="LEFT",
        description="Left",
        meaning=HP["0012835"])
    UNILATERAL = PermissibleValue(
        text="UNILATERAL",
        description="Unilateral",
        meaning=HP["0012833"])
    BILATERAL = PermissibleValue(
        text="BILATERAL",
        description="Bilateral",
        meaning=HP["0012832"])

    _defn = EnumDefinition(
        name="LateralityTerms",
    )

class MedicalActionsTerms(EnumDefinitionImpl):

    ADVERSE_EVENT = PermissibleValue(
        text="ADVERSE_EVENT",
        description="Adverse Event",
        meaning=NCIT["C41331"])
    FOUR_TIMES_DAILY = PermissibleValue(
        text="FOUR_TIMES_DAILY",
        description="Four Times Daily",
        meaning=NCIT["C64530"])
    INTRA_ARTERIAL = PermissibleValue(
        text="INTRA_ARTERIAL",
        description="Intraarterial Route of Administration",
        meaning=NCIT["C38222"])
    IV_ADMINISTRATION = PermissibleValue(
        text="IV_ADMINISTRATION",
        description="Intravenous Route of Administration",
        meaning=NCIT["C38276"])
    ORAL_ADMINISTRATION = PermissibleValue(
        text="ORAL_ADMINISTRATION",
        description="Oral Route of Administration",
        meaning=NCIT["C38288"])
    ONCE = PermissibleValue(
        text="ONCE",
        description="Once",
        meaning=NCIT["C64576"])
    ONCE_DAILY = PermissibleValue(
        text="ONCE_DAILY",
        description="Once Daily",
        meaning=NCIT["C125004"])
    THREE_TIMES_DAILY = PermissibleValue(
        text="THREE_TIMES_DAILY",
        description="Three Times Daily",
        meaning=NCIT["C64527"])
    TWICE_DAILY = PermissibleValue(
        text="TWICE_DAILY",
        description="Twice Daily",
        meaning=NCIT["C64496"])

    _defn = EnumDefinition(
        name="MedicalActionsTerms",
    )

class OnsetTerms(EnumDefinitionImpl):

    ANTENATAL_ONSET = PermissibleValue(
        text="ANTENATAL_ONSET",
        description="Antenatal onset",
        meaning=HP["0030674"])
    EMBRYONAL_ONSET = PermissibleValue(
        text="EMBRYONAL_ONSET",
        description="Embryonal onset",
        meaning=HP["0011460"])
    FETAL_ONSET = PermissibleValue(
        text="FETAL_ONSET",
        description="Fetal onset",
        meaning=HP["0011461"])
    LATE_FIRST_TRIMESTER_ONSET = PermissibleValue(
        text="LATE_FIRST_TRIMESTER_ONSET",
        description="Late first trimester onset",
        meaning=HP["0034199"])
    SECOND_TRIMESTER_ONSET = PermissibleValue(
        text="SECOND_TRIMESTER_ONSET",
        description="Second trimester onset",
        meaning=HP["0034198"])
    THIRD_TRIMESTER_ONSET = PermissibleValue(
        text="THIRD_TRIMESTER_ONSET",
        description="Third trimester onset",
        meaning=HP["0034197"])
    CONGENITAL_ONSET = PermissibleValue(
        text="CONGENITAL_ONSET",
        description="Congenital onset",
        meaning=HP["0003577"])
    NEONATAL_ONSET = PermissibleValue(
        text="NEONATAL_ONSET",
        description="Neonatal onset",
        meaning=HP["0003623"])
    INFANTILE_ONSET = PermissibleValue(
        text="INFANTILE_ONSET",
        description="Infantile onset",
        meaning=HP["0003593"])
    CHILDHOOD_ONSET = PermissibleValue(
        text="CHILDHOOD_ONSET",
        description="Childhood onset",
        meaning=HP["0011463"])
    JUVENILE_ONSET = PermissibleValue(
        text="JUVENILE_ONSET",
        description="Juvenile onset",
        meaning=HP["0003621"])
    ADULT_ONSET = PermissibleValue(
        text="ADULT_ONSET",
        description="Adult onset",
        meaning=HP["0003581"])
    YOUNG_ADULT_ONSET = PermissibleValue(
        text="YOUNG_ADULT_ONSET",
        description="Young adult onset",
        meaning=HP["0011462"])
    EARLY_YOUNG_ADULT_ONSET = PermissibleValue(
        text="EARLY_YOUNG_ADULT_ONSET",
        description="Early young adult onset",
        meaning=HP["0025708"])
    INTERMEDIATE_YOUNG_ADULT_ONSET = PermissibleValue(
        text="INTERMEDIATE_YOUNG_ADULT_ONSET",
        description="Intermediate young adult onset",
        meaning=HP["0025709"])
    LATE_YOUNG_ADULT_ONSET = PermissibleValue(
        text="LATE_YOUNG_ADULT_ONSET",
        description="Late young adult onset",
        meaning=HP["0025710"])
    MIDDLE_AGE_ONSET = PermissibleValue(
        text="MIDDLE_AGE_ONSET",
        description="Middle age onset",
        meaning=HP["0003596"])
    LATE_ONSET = PermissibleValue(
        text="LATE_ONSET",
        description="Late onset",
        meaning=HP["0003584"])

    _defn = EnumDefinition(
        name="OnsetTerms",
    )

class OrganTerms(EnumDefinitionImpl):

    BRAIN = PermissibleValue(
        text="BRAIN",
        description="brain",
        meaning=UBERON["0000955"])
    CEREBELLUM = PermissibleValue(
        text="CEREBELLUM",
        description="cerebellum",
        meaning=UBERON["0002037"])
    EAR = PermissibleValue(
        text="EAR",
        description="ear",
        meaning=UBERON["0001690"])
    EYE = PermissibleValue(
        text="EYE",
        description="eye",
        meaning=UBERON["0000970"])
    HEART = PermissibleValue(
        text="HEART",
        description="heart",
        meaning=UBERON["0002107"])
    KIDNEY = PermissibleValue(
        text="KIDNEY",
        description="kidney",
        meaning=UBERON["0002113"])
    LARGE_INTESTINE = PermissibleValue(
        text="LARGE_INTESTINE",
        description="large intestine",
        meaning=UBERON["0000059"])
    LIVER = PermissibleValue(
        text="LIVER",
        description="liver",
        meaning=UBERON["0002107"])
    LUNG = PermissibleValue(
        text="LUNG",
        description="lung",
        meaning=UBERON["0002048"])
    NOSE = PermissibleValue(
        text="NOSE",
        description="nose",
        meaning=UBERON["0000004"])
    SMALL_INTESTINE = PermissibleValue(
        text="SMALL_INTESTINE",
        description="small intestine",
        meaning=UBERON["0002108"])
    SPINAL_CORD = PermissibleValue(
        text="SPINAL_CORD",
        description="spinal cord",
        meaning=UBERON["0002240"])
    SPLEEN = PermissibleValue(
        text="SPLEEN",
        description="spleen",
        meaning=UBERON["0002106"])
    TONGUE = PermissibleValue(
        text="TONGUE",
        description="tongue",
        meaning=UBERON["0001723"])
    THYMUS = PermissibleValue(
        text="THYMUS",
        description="thymus",
        meaning=UBERON["0002370"])

    _defn = EnumDefinition(
        name="OrganTerms",
    )

class ResponseTerms(EnumDefinitionImpl):

    FAVORABLE = PermissibleValue(
        text="FAVORABLE",
        description="Favorable",
        meaning=NCIT["C102560"])
    UNFAVORABLE = PermissibleValue(
        text="UNFAVORABLE",
        description="Unfavorable",
        meaning=NCIT["C102561"])

    _defn = EnumDefinition(
        name="ResponseTerms",
    )

class SpatialPatternTerms(EnumDefinitionImpl):

    PREDOMINANT_SMALL_JOINT_LOCALIZATION = PermissibleValue(
        text="PREDOMINANT_SMALL_JOINT_LOCALIZATION",
        description="Predominant small joint localization",
        meaning=HP["0032544"])
    POLYCYCLIC = PermissibleValue(
        text="POLYCYCLIC",
        description="Polycyclic",
        meaning=HP["0031450"])
    AXIAL = PermissibleValue(
        text="AXIAL",
        description="Axial",
        meaning=HP["0025287"])
    PERILOBULAR = PermissibleValue(
        text="PERILOBULAR",
        description="Perilobular",
        meaning=HP["0033813"])
    PARASEPTAL = PermissibleValue(
        text="PARASEPTAL",
        description="Paraseptal",
        meaning=HP["0033814"])
    BRONCHOCENTRIC = PermissibleValue(
        text="BRONCHOCENTRIC",
        description="Bronchocentric",
        meaning=HP["0033815"])
    CENTRILOBULAR = PermissibleValue(
        text="CENTRILOBULAR",
        description="Centrilobular",
        meaning=HP["0033816"])
    MILIARY = PermissibleValue(
        text="MILIARY",
        description="Miliary",
        meaning=HP["0033817"])
    GENERALIZED = PermissibleValue(
        text="GENERALIZED",
        description="Generalized",
        meaning=HP["0012837"])
    PERILYMPHATIC = PermissibleValue(
        text="PERILYMPHATIC",
        description="Perilymphatic",
        meaning=HP["0033819"])
    LOCALIZED = PermissibleValue(
        text="LOCALIZED",
        description="Localized",
        meaning=HP["0012838"])
    RETICULAR = PermissibleValue(
        text="RETICULAR",
        description="Reticular",
        meaning=HP["0033818"])
    DISTAL = PermissibleValue(
        text="DISTAL",
        description="Distal",
        meaning=HP["0012839"])
    CENTRAL = PermissibleValue(
        text="CENTRAL",
        description="Central",
        meaning=HP["0030645"])
    UPPER_BODY_PREDOMINANCE = PermissibleValue(
        text="UPPER_BODY_PREDOMINANCE",
        description="Upper-body predominance",
        meaning=HP["0025290"])
    JOINT_EXTENSOR_SURFACE_LOCALIZATION = PermissibleValue(
        text="JOINT_EXTENSOR_SURFACE_LOCALIZATION",
        description="Joint extensor surface localization",
        meaning=HP["0032539"])
    HERPETIFORM = PermissibleValue(
        text="HERPETIFORM",
        description="Herpetiform",
        meaning=HP["0025295"])
    MORBILLIFORM = PermissibleValue(
        text="MORBILLIFORM",
        description="Morbilliform",
        meaning=HP["0025296"])
    PERICENTRAL = PermissibleValue(
        text="PERICENTRAL",
        description="Pericentral",
        meaning=HP["0030649"])
    DERMATOMAL = PermissibleValue(
        text="DERMATOMAL",
        description="Dermatomal",
        meaning=HP["0025294"])
    MIDPERIPHERAL = PermissibleValue(
        text="MIDPERIPHERAL",
        description="Midperipheral",
        meaning=HP["0030648"])
    DISTRIBUTED_ALONG_BLASCHKO_LINES = PermissibleValue(
        text="DISTRIBUTED_ALONG_BLASCHKO_LINES",
        description="Distributed along Blaschko lines",
        meaning=HP["0025293"])
    ACRAL = PermissibleValue(
        text="ACRAL",
        description="Acral",
        meaning=HP["0025292"])
    PARACENTRAL = PermissibleValue(
        text="PARACENTRAL",
        description="Paracentral",
        meaning=HP["0030647"])
    LATERAL = PermissibleValue(
        text="LATERAL",
        description="Lateral",
        meaning=HP["0025275"])
    PERIPHERAL = PermissibleValue(
        text="PERIPHERAL",
        description="Peripheral",
        meaning=HP["0030646"])
    LOWER_BODY_PREDOMINANCE = PermissibleValue(
        text="LOWER_BODY_PREDOMINANCE",
        description="Lower-body predominance",
        meaning=HP["0025291"])
    DIFFUSE = PermissibleValue(
        text="DIFFUSE",
        description="Diffuse",
        meaning=HP["0020034"])
    PROXIMAL = PermissibleValue(
        text="PROXIMAL",
        description="Proximal",
        meaning=HP["0012840"])
    APICAL = PermissibleValue(
        text="APICAL",
        description="Apical",
        meaning=HP["0033820"])
    FOCAL = PermissibleValue(
        text="FOCAL",
        description="Focal",
        meaning=HP["0030650"])
    MULTIFOCAL = PermissibleValue(
        text="MULTIFOCAL",
        description="Multifocal",
        meaning=HP["0030651"])
    JOINT_FLEXOR_SURFACE_LOCALIZATION = PermissibleValue(
        text="JOINT_FLEXOR_SURFACE_LOCALIZATION",
        description="Jointflexorsurfacelocalization",
        meaning=HP["0032540"])

    _defn = EnumDefinition(
        name="SpatialPatternTerms",
    )

class UnitTerms(EnumDefinitionImpl):

    DEGREE = PermissibleValue(
        text="DEGREE",
        description="degree (plane angle)",
        meaning=UCUM["degree"])
    DIOPTER = PermissibleValue(
        text="DIOPTER",
        description="diopter")
    GRAM = PermissibleValue(
        text="GRAM",
        description="gram",
        meaning=UCUM["g"])
    GRAM_PER_KG = PermissibleValue(
        text="GRAM_PER_KG",
        description="gram per kilogram",
        meaning=UCUM["g/kg"])
    KILIGRAM = PermissibleValue(
        text="KILIGRAM",
        description="kiligram",
        meaning=UCUM["kg"])
    LITER = PermissibleValue(
        text="LITER",
        description="liter",
        meaning=UCUM["L"])
    METER = PermissibleValue(
        text="METER",
        description="meter",
        meaning=UCUM["m"])
    MICROGRAM = PermissibleValue(
        text="MICROGRAM",
        description="microgram",
        meaning=UCUM["ug"])
    MICROGRAM_PER_DECILITER = PermissibleValue(
        text="MICROGRAM_PER_DECILITER",
        description="microgram per deciliter",
        meaning=UCUM["ug/dL"])
    MICROGRAM_PER_LITER = PermissibleValue(
        text="MICROGRAM_PER_LITER",
        description="microgram per liter",
        meaning=UCUM["ug/L"])
    MICROLITER = PermissibleValue(
        text="MICROLITER",
        description="microliter",
        meaning=UCUM["uL"])
    MICROMETER = PermissibleValue(
        text="MICROMETER",
        description="micrometer",
        meaning=UCUM["um"])
    MILLIGRAM = PermissibleValue(
        text="MILLIGRAM",
        description="milligram",
        meaning=UCUM["mg"])
    MILLIGRAM_PER_DAY = PermissibleValue(
        text="MILLIGRAM_PER_DAY",
        description="milligram per day",
        meaning=UCUM["mg/dL"])
    MILLIGRAM_PER_DL = PermissibleValue(
        text="MILLIGRAM_PER_DL",
        description="milligram per deciliter",
        meaning=UCUM["mg/dL"])
    MILLIGRAM_PER_KG = PermissibleValue(
        text="MILLIGRAM_PER_KG",
        description="milligram per kilogram",
        meaning=UCUM["mg.kg-1"])
    MILLILITER = PermissibleValue(
        text="MILLILITER",
        description="milliliter",
        meaning=UCUM["mL"])
    MILLIMETER = PermissibleValue(
        text="MILLIMETER",
        description="millimeter",
        meaning=UCUM["mm"])
    MILLIMETRES_OF_MERCURY = PermissibleValue(
        text="MILLIMETRES_OF_MERCURY",
        description="millimetres of mercury",
        meaning=UCUM["mm%5BHg%5D"])
    MILLIMOLE = PermissibleValue(
        text="MILLIMOLE",
        description="millimole",
        meaning=UCUM["mmol"])
    MOLE = PermissibleValue(
        text="MOLE",
        description="mole",
        meaning=UCUM["mol"])
    MOLE_PER_LITER = PermissibleValue(
        text="MOLE_PER_LITER",
        description="mole per liter",
        meaning=UCUM["mol/L"])
    MOLE_PER_MILLILITER = PermissibleValue(
        text="MOLE_PER_MILLILITER",
        description="mole per milliliter",
        meaning=UCUM["mol/mL"])
    ENZYME_UNIT_PER_LITER = PermissibleValue(
        text="ENZYME_UNIT_PER_LITER",
        description="enzyme unit per liter",
        meaning=UCUM["U/L"])

    _defn = EnumDefinition(
        name="UnitTerms",
    )

class MoleculeContext(EnumDefinitionImpl):

    unspecified_molecule_context = PermissibleValue(text="unspecified_molecule_context")
    genomic = PermissibleValue(text="genomic")
    transcript = PermissibleValue(text="transcript")
    protein = PermissibleValue(text="protein")

    _defn = EnumDefinition(
        name="MoleculeContext",
    )

# Slots
class slots:
    pass

slots.cohort__description = Slot(uri=PHENOPACKETS.description, name="cohort__description", curie=PHENOPACKETS.curie('description'),
                   model_uri=PHENOPACKETS.cohort__description, domain=None, range=Optional[str])

slots.cohort__files = Slot(uri=PHENOPACKETS.files, name="cohort__files", curie=PHENOPACKETS.curie('files'),
                   model_uri=PHENOPACKETS.cohort__files, domain=None, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.cohort__id = Slot(uri=PHENOPACKETS.id, name="cohort__id", curie=PHENOPACKETS.curie('id'),
                   model_uri=PHENOPACKETS.cohort__id, domain=None, range=str)

slots.cohort__members = Slot(uri=PHENOPACKETS.members, name="cohort__members", curie=PHENOPACKETS.curie('members'),
                   model_uri=PHENOPACKETS.cohort__members, domain=None, range=Union[Union[dict, Phenopacket], list[Union[dict, Phenopacket]]])

slots.cohort__metaData = Slot(uri=PHENOPACKETS.metaData, name="cohort__metaData", curie=PHENOPACKETS.curie('metaData'),
                   model_uri=PHENOPACKETS.cohort__metaData, domain=None, range=Union[dict, MetaData])

slots.family__consanguinousParents = Slot(uri=PHENOPACKETS.consanguinousParents, name="family__consanguinousParents", curie=PHENOPACKETS.curie('consanguinousParents'),
                   model_uri=PHENOPACKETS.family__consanguinousParents, domain=None, range=Optional[Union[bool, Bool]])

slots.family__files = Slot(uri=PHENOPACKETS.files, name="family__files", curie=PHENOPACKETS.curie('files'),
                   model_uri=PHENOPACKETS.family__files, domain=None, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.family__id = Slot(uri=PHENOPACKETS.id, name="family__id", curie=PHENOPACKETS.curie('id'),
                   model_uri=PHENOPACKETS.family__id, domain=None, range=str)

slots.family__metaData = Slot(uri=PHENOPACKETS.metaData, name="family__metaData", curie=PHENOPACKETS.curie('metaData'),
                   model_uri=PHENOPACKETS.family__metaData, domain=None, range=Union[dict, MetaData])

slots.family__pedigree = Slot(uri=PHENOPACKETS.pedigree, name="family__pedigree", curie=PHENOPACKETS.curie('pedigree'),
                   model_uri=PHENOPACKETS.family__pedigree, domain=None, range=Union[dict, Pedigree])

slots.family__proband = Slot(uri=PHENOPACKETS.proband, name="family__proband", curie=PHENOPACKETS.curie('proband'),
                   model_uri=PHENOPACKETS.family__proband, domain=None, range=Union[dict, Phenopacket])

slots.family__relatives = Slot(uri=PHENOPACKETS.relatives, name="family__relatives", curie=PHENOPACKETS.curie('relatives'),
                   model_uri=PHENOPACKETS.family__relatives, domain=None, range=Optional[Union[Union[dict, Phenopacket], list[Union[dict, Phenopacket]]]])

slots.phenopacket__biosamples = Slot(uri=PHENOPACKETS.biosamples, name="phenopacket__biosamples", curie=PHENOPACKETS.curie('biosamples'),
                   model_uri=PHENOPACKETS.phenopacket__biosamples, domain=None, range=Optional[Union[Union[dict, Biosample], list[Union[dict, Biosample]]]])

slots.phenopacket__diseases = Slot(uri=PHENOPACKETS.diseases, name="phenopacket__diseases", curie=PHENOPACKETS.curie('diseases'),
                   model_uri=PHENOPACKETS.phenopacket__diseases, domain=None, range=Optional[Union[Union[dict, Disease], list[Union[dict, Disease]]]])

slots.phenopacket__files = Slot(uri=PHENOPACKETS.files, name="phenopacket__files", curie=PHENOPACKETS.curie('files'),
                   model_uri=PHENOPACKETS.phenopacket__files, domain=None, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.phenopacket__id = Slot(uri=PHENOPACKETS.id, name="phenopacket__id", curie=PHENOPACKETS.curie('id'),
                   model_uri=PHENOPACKETS.phenopacket__id, domain=None, range=str)

slots.phenopacket__interpretations = Slot(uri=PHENOPACKETS.interpretations, name="phenopacket__interpretations", curie=PHENOPACKETS.curie('interpretations'),
                   model_uri=PHENOPACKETS.phenopacket__interpretations, domain=None, range=Optional[Union[Union[dict, Interpretation], list[Union[dict, Interpretation]]]])

slots.phenopacket__measurements = Slot(uri=PHENOPACKETS.measurements, name="phenopacket__measurements", curie=PHENOPACKETS.curie('measurements'),
                   model_uri=PHENOPACKETS.phenopacket__measurements, domain=None, range=Optional[Union[Union[dict, Measurement], list[Union[dict, Measurement]]]])

slots.phenopacket__medicalActions = Slot(uri=PHENOPACKETS.medicalActions, name="phenopacket__medicalActions", curie=PHENOPACKETS.curie('medicalActions'),
                   model_uri=PHENOPACKETS.phenopacket__medicalActions, domain=None, range=Optional[Union[Union[dict, MedicalAction], list[Union[dict, MedicalAction]]]])

slots.phenopacket__metaData = Slot(uri=PHENOPACKETS.metaData, name="phenopacket__metaData", curie=PHENOPACKETS.curie('metaData'),
                   model_uri=PHENOPACKETS.phenopacket__metaData, domain=None, range=Union[dict, MetaData])

slots.phenopacket__phenotypicFeatures = Slot(uri=PHENOPACKETS.phenotypicFeatures, name="phenopacket__phenotypicFeatures", curie=PHENOPACKETS.curie('phenotypicFeatures'),
                   model_uri=PHENOPACKETS.phenopacket__phenotypicFeatures, domain=None, range=Optional[Union[Union[dict, PhenotypicFeature], list[Union[dict, PhenotypicFeature]]]])

slots.phenopacket__subject = Slot(uri=PHENOPACKETS.subject, name="phenopacket__subject", curie=PHENOPACKETS.curie('subject'),
                   model_uri=PHENOPACKETS.phenopacket__subject, domain=None, range=Optional[Union[dict, Individual]])

slots.age__iso8601duration = Slot(uri=BASE.iso8601duration, name="age__iso8601duration", curie=BASE.curie('iso8601duration'),
                   model_uri=PHENOPACKETS.age__iso8601duration, domain=None, range=str)

slots.ageRange__end = Slot(uri=BASE.end, name="ageRange__end", curie=BASE.curie('end'),
                   model_uri=PHENOPACKETS.ageRange__end, domain=None, range=Union[dict, Age])

slots.ageRange__start = Slot(uri=BASE.start, name="ageRange__start", curie=BASE.curie('start'),
                   model_uri=PHENOPACKETS.ageRange__start, domain=None, range=Union[dict, Age])

slots.dictionaryEntry__key = Slot(uri=BASE.key, name="dictionaryEntry__key", curie=BASE.curie('key'),
                   model_uri=PHENOPACKETS.dictionaryEntry__key, domain=None, range=URIRef)

slots.dictionaryEntry__value = Slot(uri=BASE.value, name="dictionaryEntry__value", curie=BASE.curie('value'),
                   model_uri=PHENOPACKETS.dictionaryEntry__value, domain=None, range=Optional[str])

slots.evidence__evidenceCode = Slot(uri=BASE.evidenceCode, name="evidence__evidenceCode", curie=BASE.curie('evidenceCode'),
                   model_uri=PHENOPACKETS.evidence__evidenceCode, domain=None, range=Union[dict, OntologyClass])

slots.evidence__reference = Slot(uri=BASE.reference, name="evidence__reference", curie=BASE.curie('reference'),
                   model_uri=PHENOPACKETS.evidence__reference, domain=None, range=Optional[Union[dict, ExternalReference]])

slots.externalReference__description = Slot(uri=BASE.description, name="externalReference__description", curie=BASE.curie('description'),
                   model_uri=PHENOPACKETS.externalReference__description, domain=None, range=Optional[str])

slots.externalReference__id = Slot(uri=BASE.id, name="externalReference__id", curie=BASE.curie('id'),
                   model_uri=PHENOPACKETS.externalReference__id, domain=None, range=Optional[str])

slots.externalReference__reference = Slot(uri=BASE.reference, name="externalReference__reference", curie=BASE.curie('reference'),
                   model_uri=PHENOPACKETS.externalReference__reference, domain=None, range=Optional[str])

slots.file__fileAttributes = Slot(uri=BASE.fileAttributes, name="file__fileAttributes", curie=BASE.curie('fileAttributes'),
                   model_uri=PHENOPACKETS.file__fileAttributes, domain=None, range=Optional[Union[dict[Union[str, DictionaryEntryKey], Union[dict, DictionaryEntry]], list[Union[dict, DictionaryEntry]]]])

slots.file__individualToFileIdentifiers = Slot(uri=BASE.individualToFileIdentifiers, name="file__individualToFileIdentifiers", curie=BASE.curie('individualToFileIdentifiers'),
                   model_uri=PHENOPACKETS.file__individualToFileIdentifiers, domain=None, range=Optional[Union[dict[Union[str, DictionaryEntryKey], Union[dict, DictionaryEntry]], list[Union[dict, DictionaryEntry]]]])

slots.file__uri = Slot(uri=BASE.uri, name="file__uri", curie=BASE.curie('uri'),
                   model_uri=PHENOPACKETS.file__uri, domain=None, range=str)

slots.gestationalAge__days = Slot(uri=BASE.days, name="gestationalAge__days", curie=BASE.curie('days'),
                   model_uri=PHENOPACKETS.gestationalAge__days, domain=None, range=Optional[int])

slots.gestationalAge__weeks = Slot(uri=BASE.weeks, name="gestationalAge__weeks", curie=BASE.curie('weeks'),
                   model_uri=PHENOPACKETS.gestationalAge__weeks, domain=None, range=int)

slots.ontologyClass__id = Slot(uri=BASE.id, name="ontologyClass__id", curie=BASE.curie('id'),
                   model_uri=PHENOPACKETS.ontologyClass__id, domain=None, range=URIRef)

slots.ontologyClass__label = Slot(uri=BASE.label, name="ontologyClass__label", curie=BASE.curie('label'),
                   model_uri=PHENOPACKETS.ontologyClass__label, domain=None, range=str)

slots.procedure__bodySite = Slot(uri=BASE.bodySite, name="procedure__bodySite", curie=BASE.curie('bodySite'),
                   model_uri=PHENOPACKETS.procedure__bodySite, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.procedure__code = Slot(uri=BASE.code, name="procedure__code", curie=BASE.curie('code'),
                   model_uri=PHENOPACKETS.procedure__code, domain=None, range=Union[dict, OntologyClass])

slots.procedure__performed = Slot(uri=BASE.performed, name="procedure__performed", curie=BASE.curie('performed'),
                   model_uri=PHENOPACKETS.procedure__performed, domain=None, range=Optional[Union[dict, TimeElement]])

slots.timeElement__age = Slot(uri=BASE.age, name="timeElement__age", curie=BASE.curie('age'),
                   model_uri=PHENOPACKETS.timeElement__age, domain=None, range=Optional[Union[dict, Age]])

slots.timeElement__ageRange = Slot(uri=BASE.ageRange, name="timeElement__ageRange", curie=BASE.curie('ageRange'),
                   model_uri=PHENOPACKETS.timeElement__ageRange, domain=None, range=Optional[Union[dict, AgeRange]])

slots.timeElement__gestationalAge = Slot(uri=BASE.gestationalAge, name="timeElement__gestationalAge", curie=BASE.curie('gestationalAge'),
                   model_uri=PHENOPACKETS.timeElement__gestationalAge, domain=None, range=Optional[Union[dict, GestationalAge]])

slots.timeElement__interval = Slot(uri=BASE.interval, name="timeElement__interval", curie=BASE.curie('interval'),
                   model_uri=PHENOPACKETS.timeElement__interval, domain=None, range=Optional[Union[dict, TimeInterval]])

slots.timeElement__ontologyClass = Slot(uri=BASE.ontologyClass, name="timeElement__ontologyClass", curie=BASE.curie('ontologyClass'),
                   model_uri=PHENOPACKETS.timeElement__ontologyClass, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.timeElement__timestamp = Slot(uri=BASE.timestamp, name="timeElement__timestamp", curie=BASE.curie('timestamp'),
                   model_uri=PHENOPACKETS.timeElement__timestamp, domain=None, range=Optional[str])

slots.timeInterval__end = Slot(uri=BASE.end, name="timeInterval__end", curie=BASE.curie('end'),
                   model_uri=PHENOPACKETS.timeInterval__end, domain=None, range=str)

slots.timeInterval__start = Slot(uri=BASE.start, name="timeInterval__start", curie=BASE.curie('start'),
                   model_uri=PHENOPACKETS.timeInterval__start, domain=None, range=str)

slots.biosample__derivedFromId = Slot(uri=BIOSAMPLE.derivedFromId, name="biosample__derivedFromId", curie=BIOSAMPLE.curie('derivedFromId'),
                   model_uri=PHENOPACKETS.biosample__derivedFromId, domain=None, range=Optional[str])

slots.biosample__description = Slot(uri=BIOSAMPLE.description, name="biosample__description", curie=BIOSAMPLE.curie('description'),
                   model_uri=PHENOPACKETS.biosample__description, domain=None, range=Optional[str])

slots.biosample__diagnosticMarkers = Slot(uri=BIOSAMPLE.diagnosticMarkers, name="biosample__diagnosticMarkers", curie=BIOSAMPLE.curie('diagnosticMarkers'),
                   model_uri=PHENOPACKETS.biosample__diagnosticMarkers, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.biosample__files = Slot(uri=BIOSAMPLE.files, name="biosample__files", curie=BIOSAMPLE.curie('files'),
                   model_uri=PHENOPACKETS.biosample__files, domain=None, range=Optional[Union[Union[dict, File], list[Union[dict, File]]]])

slots.biosample__histologicalDiagnosis = Slot(uri=BIOSAMPLE.histologicalDiagnosis, name="biosample__histologicalDiagnosis", curie=BIOSAMPLE.curie('histologicalDiagnosis'),
                   model_uri=PHENOPACKETS.biosample__histologicalDiagnosis, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__id = Slot(uri=BIOSAMPLE.id, name="biosample__id", curie=BIOSAMPLE.curie('id'),
                   model_uri=PHENOPACKETS.biosample__id, domain=None, range=str)

slots.biosample__individualId = Slot(uri=BIOSAMPLE.individualId, name="biosample__individualId", curie=BIOSAMPLE.curie('individualId'),
                   model_uri=PHENOPACKETS.biosample__individualId, domain=None, range=Optional[str])

slots.biosample__materialSample = Slot(uri=BIOSAMPLE.materialSample, name="biosample__materialSample", curie=BIOSAMPLE.curie('materialSample'),
                   model_uri=PHENOPACKETS.biosample__materialSample, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__measurements = Slot(uri=BIOSAMPLE.measurements, name="biosample__measurements", curie=BIOSAMPLE.curie('measurements'),
                   model_uri=PHENOPACKETS.biosample__measurements, domain=None, range=Optional[Union[Union[dict, Measurement], list[Union[dict, Measurement]]]])

slots.biosample__pathologicalStage = Slot(uri=BIOSAMPLE.pathologicalStage, name="biosample__pathologicalStage", curie=BIOSAMPLE.curie('pathologicalStage'),
                   model_uri=PHENOPACKETS.biosample__pathologicalStage, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__pathologicalTnmFinding = Slot(uri=BIOSAMPLE.pathologicalTnmFinding, name="biosample__pathologicalTnmFinding", curie=BIOSAMPLE.curie('pathologicalTnmFinding'),
                   model_uri=PHENOPACKETS.biosample__pathologicalTnmFinding, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.biosample__phenotypicFeatures = Slot(uri=BIOSAMPLE.phenotypicFeatures, name="biosample__phenotypicFeatures", curie=BIOSAMPLE.curie('phenotypicFeatures'),
                   model_uri=PHENOPACKETS.biosample__phenotypicFeatures, domain=None, range=Optional[Union[Union[dict, PhenotypicFeature], list[Union[dict, PhenotypicFeature]]]])

slots.biosample__procedure = Slot(uri=BIOSAMPLE.procedure, name="biosample__procedure", curie=BIOSAMPLE.curie('procedure'),
                   model_uri=PHENOPACKETS.biosample__procedure, domain=None, range=Optional[Union[dict, Procedure]])

slots.biosample__sampleProcessing = Slot(uri=BIOSAMPLE.sampleProcessing, name="biosample__sampleProcessing", curie=BIOSAMPLE.curie('sampleProcessing'),
                   model_uri=PHENOPACKETS.biosample__sampleProcessing, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__sampleStorage = Slot(uri=BIOSAMPLE.sampleStorage, name="biosample__sampleStorage", curie=BIOSAMPLE.curie('sampleStorage'),
                   model_uri=PHENOPACKETS.biosample__sampleStorage, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__sampleType = Slot(uri=BIOSAMPLE.sampleType, name="biosample__sampleType", curie=BIOSAMPLE.curie('sampleType'),
                   model_uri=PHENOPACKETS.biosample__sampleType, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__sampledTissue = Slot(uri=BIOSAMPLE.sampledTissue, name="biosample__sampledTissue", curie=BIOSAMPLE.curie('sampledTissue'),
                   model_uri=PHENOPACKETS.biosample__sampledTissue, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__taxonomy = Slot(uri=BIOSAMPLE.taxonomy, name="biosample__taxonomy", curie=BIOSAMPLE.curie('taxonomy'),
                   model_uri=PHENOPACKETS.biosample__taxonomy, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__timeOfCollection = Slot(uri=BIOSAMPLE.timeOfCollection, name="biosample__timeOfCollection", curie=BIOSAMPLE.curie('timeOfCollection'),
                   model_uri=PHENOPACKETS.biosample__timeOfCollection, domain=None, range=Optional[Union[dict, TimeElement]])

slots.biosample__tumorGrade = Slot(uri=BIOSAMPLE.tumorGrade, name="biosample__tumorGrade", curie=BIOSAMPLE.curie('tumorGrade'),
                   model_uri=PHENOPACKETS.biosample__tumorGrade, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.biosample__tumorProgression = Slot(uri=BIOSAMPLE.tumorProgression, name="biosample__tumorProgression", curie=BIOSAMPLE.curie('tumorProgression'),
                   model_uri=PHENOPACKETS.biosample__tumorProgression, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.disease__clinicalTnmFinding = Slot(uri=DISEASE.clinicalTnmFinding, name="disease__clinicalTnmFinding", curie=DISEASE.curie('clinicalTnmFinding'),
                   model_uri=PHENOPACKETS.disease__clinicalTnmFinding, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.disease__diseaseStage = Slot(uri=DISEASE.diseaseStage, name="disease__diseaseStage", curie=DISEASE.curie('diseaseStage'),
                   model_uri=PHENOPACKETS.disease__diseaseStage, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.disease__excluded = Slot(uri=DISEASE.excluded, name="disease__excluded", curie=DISEASE.curie('excluded'),
                   model_uri=PHENOPACKETS.disease__excluded, domain=None, range=Optional[Union[bool, Bool]])

slots.disease__laterality = Slot(uri=DISEASE.laterality, name="disease__laterality", curie=DISEASE.curie('laterality'),
                   model_uri=PHENOPACKETS.disease__laterality, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.disease__onset = Slot(uri=DISEASE.onset, name="disease__onset", curie=DISEASE.curie('onset'),
                   model_uri=PHENOPACKETS.disease__onset, domain=None, range=Optional[Union[dict, TimeElement]])

slots.disease__primarySite = Slot(uri=DISEASE.primarySite, name="disease__primarySite", curie=DISEASE.curie('primarySite'),
                   model_uri=PHENOPACKETS.disease__primarySite, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.disease__resolution = Slot(uri=DISEASE.resolution, name="disease__resolution", curie=DISEASE.curie('resolution'),
                   model_uri=PHENOPACKETS.disease__resolution, domain=None, range=Optional[Union[dict, TimeElement]])

slots.disease__term = Slot(uri=DISEASE.term, name="disease__term", curie=DISEASE.curie('term'),
                   model_uri=PHENOPACKETS.disease__term, domain=None, range=Union[dict, OntologyClass])

slots.diagnosis__disease = Slot(uri=INTERPRETATION.disease, name="diagnosis__disease", curie=INTERPRETATION.curie('disease'),
                   model_uri=PHENOPACKETS.diagnosis__disease, domain=None, range=Union[dict, OntologyClass])

slots.diagnosis__genomicInterpretations = Slot(uri=INTERPRETATION.genomicInterpretations, name="diagnosis__genomicInterpretations", curie=INTERPRETATION.curie('genomicInterpretations'),
                   model_uri=PHENOPACKETS.diagnosis__genomicInterpretations, domain=None, range=Optional[Union[Union[dict, GenomicInterpretation], list[Union[dict, GenomicInterpretation]]]])

slots.genomicInterpretation__gene = Slot(uri=INTERPRETATION.gene, name="genomicInterpretation__gene", curie=INTERPRETATION.curie('gene'),
                   model_uri=PHENOPACKETS.genomicInterpretation__gene, domain=None, range=Optional[Union[dict, GeneDescriptor]])

slots.genomicInterpretation__interpretationStatus = Slot(uri=INTERPRETATION.interpretationStatus, name="genomicInterpretation__interpretationStatus", curie=INTERPRETATION.curie('interpretationStatus'),
                   model_uri=PHENOPACKETS.genomicInterpretation__interpretationStatus, domain=None, range=Optional[Union[str, "InterpretationStatus"]])

slots.genomicInterpretation__subjectOrBiosampleId = Slot(uri=INTERPRETATION.subjectOrBiosampleId, name="genomicInterpretation__subjectOrBiosampleId", curie=INTERPRETATION.curie('subjectOrBiosampleId'),
                   model_uri=PHENOPACKETS.genomicInterpretation__subjectOrBiosampleId, domain=None, range=str)

slots.genomicInterpretation__variantInterpretation = Slot(uri=INTERPRETATION.variantInterpretation, name="genomicInterpretation__variantInterpretation", curie=INTERPRETATION.curie('variantInterpretation'),
                   model_uri=PHENOPACKETS.genomicInterpretation__variantInterpretation, domain=None, range=Optional[Union[dict, VariantInterpretation]])

slots.interpretation__diagnosis = Slot(uri=INTERPRETATION.diagnosis, name="interpretation__diagnosis", curie=INTERPRETATION.curie('diagnosis'),
                   model_uri=PHENOPACKETS.interpretation__diagnosis, domain=None, range=Optional[Union[dict, Diagnosis]])

slots.interpretation__id = Slot(uri=INTERPRETATION.id, name="interpretation__id", curie=INTERPRETATION.curie('id'),
                   model_uri=PHENOPACKETS.interpretation__id, domain=None, range=str)

slots.interpretation__progressStatus = Slot(uri=INTERPRETATION.progressStatus, name="interpretation__progressStatus", curie=INTERPRETATION.curie('progressStatus'),
                   model_uri=PHENOPACKETS.interpretation__progressStatus, domain=None, range=Optional[Union[str, "ProgressStatus"]])

slots.interpretation__summary = Slot(uri=INTERPRETATION.summary, name="interpretation__summary", curie=INTERPRETATION.curie('summary'),
                   model_uri=PHENOPACKETS.interpretation__summary, domain=None, range=Optional[str])

slots.variantInterpretation__acmgPathogenicityClassification = Slot(uri=INTERPRETATION.acmgPathogenicityClassification, name="variantInterpretation__acmgPathogenicityClassification", curie=INTERPRETATION.curie('acmgPathogenicityClassification'),
                   model_uri=PHENOPACKETS.variantInterpretation__acmgPathogenicityClassification, domain=None, range=Optional[Union[str, "AcmgPathogenicityClassification"]])

slots.variantInterpretation__therapeuticActionability = Slot(uri=INTERPRETATION.therapeuticActionability, name="variantInterpretation__therapeuticActionability", curie=INTERPRETATION.curie('therapeuticActionability'),
                   model_uri=PHENOPACKETS.variantInterpretation__therapeuticActionability, domain=None, range=Optional[Union[str, "TherapeuticActionability"]])

slots.variantInterpretation__variationDescriptor = Slot(uri=INTERPRETATION.variationDescriptor, name="variantInterpretation__variationDescriptor", curie=INTERPRETATION.curie('variationDescriptor'),
                   model_uri=PHENOPACKETS.variantInterpretation__variationDescriptor, domain=None, range=Union[dict, VariationDescriptor])

slots.individual__alternateIds = Slot(uri=INDIVIDUAL.alternateIds, name="individual__alternateIds", curie=INDIVIDUAL.curie('alternateIds'),
                   model_uri=PHENOPACKETS.individual__alternateIds, domain=None, range=Optional[Union[str, list[str]]])

slots.individual__dateOfBirth = Slot(uri=INDIVIDUAL.dateOfBirth, name="individual__dateOfBirth", curie=INDIVIDUAL.curie('dateOfBirth'),
                   model_uri=PHENOPACKETS.individual__dateOfBirth, domain=None, range=Optional[str])

slots.individual__gender = Slot(uri=INDIVIDUAL.gender, name="individual__gender", curie=INDIVIDUAL.curie('gender'),
                   model_uri=PHENOPACKETS.individual__gender, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.individual__id = Slot(uri=INDIVIDUAL.id, name="individual__id", curie=INDIVIDUAL.curie('id'),
                   model_uri=PHENOPACKETS.individual__id, domain=None, range=str)

slots.individual__karyotypicSex = Slot(uri=INDIVIDUAL.karyotypicSex, name="individual__karyotypicSex", curie=INDIVIDUAL.curie('karyotypicSex'),
                   model_uri=PHENOPACKETS.individual__karyotypicSex, domain=None, range=Optional[Union[str, "KaryotypicSex"]])

slots.individual__sex = Slot(uri=INDIVIDUAL.sex, name="individual__sex", curie=INDIVIDUAL.curie('sex'),
                   model_uri=PHENOPACKETS.individual__sex, domain=None, range=Optional[Union[str, "Sex"]])

slots.individual__taxonomy = Slot(uri=INDIVIDUAL.taxonomy, name="individual__taxonomy", curie=INDIVIDUAL.curie('taxonomy'),
                   model_uri=PHENOPACKETS.individual__taxonomy, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.individual__timeAtLastEncounter = Slot(uri=INDIVIDUAL.timeAtLastEncounter, name="individual__timeAtLastEncounter", curie=INDIVIDUAL.curie('timeAtLastEncounter'),
                   model_uri=PHENOPACKETS.individual__timeAtLastEncounter, domain=None, range=Optional[Union[dict, TimeElement]])

slots.individual__vitalStatus = Slot(uri=INDIVIDUAL.vitalStatus, name="individual__vitalStatus", curie=INDIVIDUAL.curie('vitalStatus'),
                   model_uri=PHENOPACKETS.individual__vitalStatus, domain=None, range=Optional[Union[dict, VitalStatus]])

slots.vitalStatus__causeOfDeath = Slot(uri=INDIVIDUAL.causeOfDeath, name="vitalStatus__causeOfDeath", curie=INDIVIDUAL.curie('causeOfDeath'),
                   model_uri=PHENOPACKETS.vitalStatus__causeOfDeath, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.vitalStatus__status = Slot(uri=INDIVIDUAL.status, name="vitalStatus__status", curie=INDIVIDUAL.curie('status'),
                   model_uri=PHENOPACKETS.vitalStatus__status, domain=None, range=Optional[Union[str, "Status"]])

slots.vitalStatus__survivalTimeInDays = Slot(uri=INDIVIDUAL.survivalTimeInDays, name="vitalStatus__survivalTimeInDays", curie=INDIVIDUAL.curie('survivalTimeInDays'),
                   model_uri=PHENOPACKETS.vitalStatus__survivalTimeInDays, domain=None, range=Optional[int])

slots.vitalStatus__timeOfDeath = Slot(uri=INDIVIDUAL.timeOfDeath, name="vitalStatus__timeOfDeath", curie=INDIVIDUAL.curie('timeOfDeath'),
                   model_uri=PHENOPACKETS.vitalStatus__timeOfDeath, domain=None, range=Optional[Union[dict, TimeElement]])

slots.complexValue__typedQuantities = Slot(uri=MEASUREMENT.typedQuantities, name="complexValue__typedQuantities", curie=MEASUREMENT.curie('typedQuantities'),
                   model_uri=PHENOPACKETS.complexValue__typedQuantities, domain=None, range=Union[Union[dict, TypedQuantity], list[Union[dict, TypedQuantity]]])

slots.measurement__assay = Slot(uri=MEASUREMENT.assay, name="measurement__assay", curie=MEASUREMENT.curie('assay'),
                   model_uri=PHENOPACKETS.measurement__assay, domain=None, range=Union[dict, OntologyClass])

slots.measurement__complexValue = Slot(uri=MEASUREMENT.complexValue, name="measurement__complexValue", curie=MEASUREMENT.curie('complexValue'),
                   model_uri=PHENOPACKETS.measurement__complexValue, domain=None, range=Optional[Union[dict, ComplexValue]])

slots.measurement__description = Slot(uri=MEASUREMENT.description, name="measurement__description", curie=MEASUREMENT.curie('description'),
                   model_uri=PHENOPACKETS.measurement__description, domain=None, range=Optional[str])

slots.measurement__procedure = Slot(uri=MEASUREMENT.procedure, name="measurement__procedure", curie=MEASUREMENT.curie('procedure'),
                   model_uri=PHENOPACKETS.measurement__procedure, domain=None, range=Optional[Union[dict, Procedure]])

slots.measurement__timeObserved = Slot(uri=MEASUREMENT.timeObserved, name="measurement__timeObserved", curie=MEASUREMENT.curie('timeObserved'),
                   model_uri=PHENOPACKETS.measurement__timeObserved, domain=None, range=Optional[Union[dict, TimeElement]])

slots.measurement__value = Slot(uri=MEASUREMENT.value, name="measurement__value", curie=MEASUREMENT.curie('value'),
                   model_uri=PHENOPACKETS.measurement__value, domain=None, range=Optional[Union[dict, Value]])

slots.quantity__referenceRange = Slot(uri=MEASUREMENT.referenceRange, name="quantity__referenceRange", curie=MEASUREMENT.curie('referenceRange'),
                   model_uri=PHENOPACKETS.quantity__referenceRange, domain=None, range=Optional[Union[dict, ReferenceRange]])

slots.quantity__unit = Slot(uri=MEASUREMENT.unit, name="quantity__unit", curie=MEASUREMENT.curie('unit'),
                   model_uri=PHENOPACKETS.quantity__unit, domain=None, range=Union[dict, OntologyClass])

slots.quantity__value = Slot(uri=MEASUREMENT.value, name="quantity__value", curie=MEASUREMENT.curie('value'),
                   model_uri=PHENOPACKETS.quantity__value, domain=None, range=float)

slots.referenceRange__high = Slot(uri=MEASUREMENT.high, name="referenceRange__high", curie=MEASUREMENT.curie('high'),
                   model_uri=PHENOPACKETS.referenceRange__high, domain=None, range=float)

slots.referenceRange__low = Slot(uri=MEASUREMENT.low, name="referenceRange__low", curie=MEASUREMENT.curie('low'),
                   model_uri=PHENOPACKETS.referenceRange__low, domain=None, range=float)

slots.referenceRange__unit = Slot(uri=MEASUREMENT.unit, name="referenceRange__unit", curie=MEASUREMENT.curie('unit'),
                   model_uri=PHENOPACKETS.referenceRange__unit, domain=None, range=Union[dict, OntologyClass])

slots.typedQuantity__quantity = Slot(uri=MEASUREMENT.quantity, name="typedQuantity__quantity", curie=MEASUREMENT.curie('quantity'),
                   model_uri=PHENOPACKETS.typedQuantity__quantity, domain=None, range=Union[dict, Quantity])

slots.typedQuantity__type = Slot(uri=MEASUREMENT.type, name="typedQuantity__type", curie=MEASUREMENT.curie('type'),
                   model_uri=PHENOPACKETS.typedQuantity__type, domain=None, range=Union[dict, OntologyClass])

slots.value__ontologyClass = Slot(uri=MEASUREMENT.ontologyClass, name="value__ontologyClass", curie=MEASUREMENT.curie('ontologyClass'),
                   model_uri=PHENOPACKETS.value__ontologyClass, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.value__quantity = Slot(uri=MEASUREMENT.quantity, name="value__quantity", curie=MEASUREMENT.curie('quantity'),
                   model_uri=PHENOPACKETS.value__quantity, domain=None, range=Optional[Union[dict, Quantity]])

slots.doseInterval__interval = Slot(uri=MEDICAL_ACTION.interval, name="doseInterval__interval", curie=MEDICAL_ACTION.curie('interval'),
                   model_uri=PHENOPACKETS.doseInterval__interval, domain=None, range=Union[dict, TimeInterval])

slots.doseInterval__quantity = Slot(uri=MEDICAL_ACTION.quantity, name="doseInterval__quantity", curie=MEDICAL_ACTION.curie('quantity'),
                   model_uri=PHENOPACKETS.doseInterval__quantity, domain=None, range=Union[dict, Quantity])

slots.doseInterval__scheduleFrequency = Slot(uri=MEDICAL_ACTION.scheduleFrequency, name="doseInterval__scheduleFrequency", curie=MEDICAL_ACTION.curie('scheduleFrequency'),
                   model_uri=PHENOPACKETS.doseInterval__scheduleFrequency, domain=None, range=Union[dict, OntologyClass])

slots.medicalAction__adverseEvents = Slot(uri=MEDICAL_ACTION.adverseEvents, name="medicalAction__adverseEvents", curie=MEDICAL_ACTION.curie('adverseEvents'),
                   model_uri=PHENOPACKETS.medicalAction__adverseEvents, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.medicalAction__procedure = Slot(uri=MEDICAL_ACTION.procedure, name="medicalAction__procedure", curie=MEDICAL_ACTION.curie('procedure'),
                   model_uri=PHENOPACKETS.medicalAction__procedure, domain=None, range=Optional[Union[dict, Procedure]])

slots.medicalAction__radiationTherapy = Slot(uri=MEDICAL_ACTION.radiationTherapy, name="medicalAction__radiationTherapy", curie=MEDICAL_ACTION.curie('radiationTherapy'),
                   model_uri=PHENOPACKETS.medicalAction__radiationTherapy, domain=None, range=Optional[Union[dict, RadiationTherapy]])

slots.medicalAction__responseToTreatment = Slot(uri=MEDICAL_ACTION.responseToTreatment, name="medicalAction__responseToTreatment", curie=MEDICAL_ACTION.curie('responseToTreatment'),
                   model_uri=PHENOPACKETS.medicalAction__responseToTreatment, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.medicalAction__therapeuticRegimen = Slot(uri=MEDICAL_ACTION.therapeuticRegimen, name="medicalAction__therapeuticRegimen", curie=MEDICAL_ACTION.curie('therapeuticRegimen'),
                   model_uri=PHENOPACKETS.medicalAction__therapeuticRegimen, domain=None, range=Optional[Union[dict, TherapeuticRegimen]])

slots.medicalAction__treatment = Slot(uri=MEDICAL_ACTION.treatment, name="medicalAction__treatment", curie=MEDICAL_ACTION.curie('treatment'),
                   model_uri=PHENOPACKETS.medicalAction__treatment, domain=None, range=Optional[Union[dict, Treatment]])

slots.medicalAction__treatmentIntent = Slot(uri=MEDICAL_ACTION.treatmentIntent, name="medicalAction__treatmentIntent", curie=MEDICAL_ACTION.curie('treatmentIntent'),
                   model_uri=PHENOPACKETS.medicalAction__treatmentIntent, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.medicalAction__treatmentTarget = Slot(uri=MEDICAL_ACTION.treatmentTarget, name="medicalAction__treatmentTarget", curie=MEDICAL_ACTION.curie('treatmentTarget'),
                   model_uri=PHENOPACKETS.medicalAction__treatmentTarget, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.medicalAction__treatmentTerminationReason = Slot(uri=MEDICAL_ACTION.treatmentTerminationReason, name="medicalAction__treatmentTerminationReason", curie=MEDICAL_ACTION.curie('treatmentTerminationReason'),
                   model_uri=PHENOPACKETS.medicalAction__treatmentTerminationReason, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.radiationTherapy__bodySite = Slot(uri=MEDICAL_ACTION.bodySite, name="radiationTherapy__bodySite", curie=MEDICAL_ACTION.curie('bodySite'),
                   model_uri=PHENOPACKETS.radiationTherapy__bodySite, domain=None, range=Union[dict, OntologyClass])

slots.radiationTherapy__dosage = Slot(uri=MEDICAL_ACTION.dosage, name="radiationTherapy__dosage", curie=MEDICAL_ACTION.curie('dosage'),
                   model_uri=PHENOPACKETS.radiationTherapy__dosage, domain=None, range=int)

slots.radiationTherapy__fractions = Slot(uri=MEDICAL_ACTION.fractions, name="radiationTherapy__fractions", curie=MEDICAL_ACTION.curie('fractions'),
                   model_uri=PHENOPACKETS.radiationTherapy__fractions, domain=None, range=int)

slots.radiationTherapy__modality = Slot(uri=MEDICAL_ACTION.modality, name="radiationTherapy__modality", curie=MEDICAL_ACTION.curie('modality'),
                   model_uri=PHENOPACKETS.radiationTherapy__modality, domain=None, range=Union[dict, OntologyClass])

slots.therapeuticRegimen__endTime = Slot(uri=MEDICAL_ACTION.endTime, name="therapeuticRegimen__endTime", curie=MEDICAL_ACTION.curie('endTime'),
                   model_uri=PHENOPACKETS.therapeuticRegimen__endTime, domain=None, range=Optional[Union[dict, TimeElement]])

slots.therapeuticRegimen__externalReference = Slot(uri=MEDICAL_ACTION.externalReference, name="therapeuticRegimen__externalReference", curie=MEDICAL_ACTION.curie('externalReference'),
                   model_uri=PHENOPACKETS.therapeuticRegimen__externalReference, domain=None, range=Optional[Union[dict, ExternalReference]])

slots.therapeuticRegimen__ontologyClass = Slot(uri=MEDICAL_ACTION.ontologyClass, name="therapeuticRegimen__ontologyClass", curie=MEDICAL_ACTION.curie('ontologyClass'),
                   model_uri=PHENOPACKETS.therapeuticRegimen__ontologyClass, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.therapeuticRegimen__regimenStatus = Slot(uri=MEDICAL_ACTION.regimenStatus, name="therapeuticRegimen__regimenStatus", curie=MEDICAL_ACTION.curie('regimenStatus'),
                   model_uri=PHENOPACKETS.therapeuticRegimen__regimenStatus, domain=None, range=Optional[Union[str, "RegimenStatus"]])

slots.therapeuticRegimen__startTime = Slot(uri=MEDICAL_ACTION.startTime, name="therapeuticRegimen__startTime", curie=MEDICAL_ACTION.curie('startTime'),
                   model_uri=PHENOPACKETS.therapeuticRegimen__startTime, domain=None, range=Optional[Union[dict, TimeElement]])

slots.treatment__agent = Slot(uri=MEDICAL_ACTION.agent, name="treatment__agent", curie=MEDICAL_ACTION.curie('agent'),
                   model_uri=PHENOPACKETS.treatment__agent, domain=None, range=Union[dict, OntologyClass])

slots.treatment__cumulativeDose = Slot(uri=MEDICAL_ACTION.cumulativeDose, name="treatment__cumulativeDose", curie=MEDICAL_ACTION.curie('cumulativeDose'),
                   model_uri=PHENOPACKETS.treatment__cumulativeDose, domain=None, range=Optional[Union[dict, Quantity]])

slots.treatment__doseIntervals = Slot(uri=MEDICAL_ACTION.doseIntervals, name="treatment__doseIntervals", curie=MEDICAL_ACTION.curie('doseIntervals'),
                   model_uri=PHENOPACKETS.treatment__doseIntervals, domain=None, range=Optional[Union[Union[dict, DoseInterval], list[Union[dict, DoseInterval]]]])

slots.treatment__drugType = Slot(uri=MEDICAL_ACTION.drugType, name="treatment__drugType", curie=MEDICAL_ACTION.curie('drugType'),
                   model_uri=PHENOPACKETS.treatment__drugType, domain=None, range=Optional[Union[str, "DrugType"]])

slots.treatment__routeOfAdministration = Slot(uri=MEDICAL_ACTION.routeOfAdministration, name="treatment__routeOfAdministration", curie=MEDICAL_ACTION.curie('routeOfAdministration'),
                   model_uri=PHENOPACKETS.treatment__routeOfAdministration, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.metaData__created = Slot(uri=META_DATA.created, name="metaData__created", curie=META_DATA.curie('created'),
                   model_uri=PHENOPACKETS.metaData__created, domain=None, range=str)

slots.metaData__createdBy = Slot(uri=META_DATA.createdBy, name="metaData__createdBy", curie=META_DATA.curie('createdBy'),
                   model_uri=PHENOPACKETS.metaData__createdBy, domain=None, range=str)

slots.metaData__externalReferences = Slot(uri=META_DATA.externalReferences, name="metaData__externalReferences", curie=META_DATA.curie('externalReferences'),
                   model_uri=PHENOPACKETS.metaData__externalReferences, domain=None, range=Optional[Union[Union[dict, ExternalReference], list[Union[dict, ExternalReference]]]])

slots.metaData__phenopacketSchemaVersion = Slot(uri=META_DATA.phenopacketSchemaVersion, name="metaData__phenopacketSchemaVersion", curie=META_DATA.curie('phenopacketSchemaVersion'),
                   model_uri=PHENOPACKETS.metaData__phenopacketSchemaVersion, domain=None, range=str)

slots.metaData__resources = Slot(uri=META_DATA.resources, name="metaData__resources", curie=META_DATA.curie('resources'),
                   model_uri=PHENOPACKETS.metaData__resources, domain=None, range=Optional[Union[Union[dict, Resource], list[Union[dict, Resource]]]])

slots.metaData__submittedBy = Slot(uri=META_DATA.submittedBy, name="metaData__submittedBy", curie=META_DATA.curie('submittedBy'),
                   model_uri=PHENOPACKETS.metaData__submittedBy, domain=None, range=Optional[str])

slots.metaData__updates = Slot(uri=META_DATA.updates, name="metaData__updates", curie=META_DATA.curie('updates'),
                   model_uri=PHENOPACKETS.metaData__updates, domain=None, range=Optional[Union[Union[dict, Update], list[Union[dict, Update]]]])

slots.resource__id = Slot(uri=META_DATA.id, name="resource__id", curie=META_DATA.curie('id'),
                   model_uri=PHENOPACKETS.resource__id, domain=None, range=str)

slots.resource__iriPrefix = Slot(uri=META_DATA.iriPrefix, name="resource__iriPrefix", curie=META_DATA.curie('iriPrefix'),
                   model_uri=PHENOPACKETS.resource__iriPrefix, domain=None, range=str)

slots.resource__name = Slot(uri=META_DATA.name, name="resource__name", curie=META_DATA.curie('name'),
                   model_uri=PHENOPACKETS.resource__name, domain=None, range=str)

slots.resource__namespacePrefix = Slot(uri=META_DATA.namespacePrefix, name="resource__namespacePrefix", curie=META_DATA.curie('namespacePrefix'),
                   model_uri=PHENOPACKETS.resource__namespacePrefix, domain=None, range=str)

slots.resource__url = Slot(uri=META_DATA.url, name="resource__url", curie=META_DATA.curie('url'),
                   model_uri=PHENOPACKETS.resource__url, domain=None, range=str)

slots.resource__version = Slot(uri=META_DATA.version, name="resource__version", curie=META_DATA.curie('version'),
                   model_uri=PHENOPACKETS.resource__version, domain=None, range=str)

slots.update__comment = Slot(uri=META_DATA.comment, name="update__comment", curie=META_DATA.curie('comment'),
                   model_uri=PHENOPACKETS.update__comment, domain=None, range=Optional[str])

slots.update__timestamp = Slot(uri=META_DATA.timestamp, name="update__timestamp", curie=META_DATA.curie('timestamp'),
                   model_uri=PHENOPACKETS.update__timestamp, domain=None, range=str)

slots.update__updatedBy = Slot(uri=META_DATA.updatedBy, name="update__updatedBy", curie=META_DATA.curie('updatedBy'),
                   model_uri=PHENOPACKETS.update__updatedBy, domain=None, range=Optional[str])

slots.pedigree__persons = Slot(uri=PEDIGREE.persons, name="pedigree__persons", curie=PEDIGREE.curie('persons'),
                   model_uri=PHENOPACKETS.pedigree__persons, domain=None, range=Union[Union[dict, Person], list[Union[dict, Person]]])

slots.person__affectedStatus = Slot(uri=PEDIGREE.affectedStatus, name="person__affectedStatus", curie=PEDIGREE.curie('affectedStatus'),
                   model_uri=PHENOPACKETS.person__affectedStatus, domain=None, range=Optional[Union[str, "AffectedStatus"]])

slots.person__familyId = Slot(uri=PEDIGREE.familyId, name="person__familyId", curie=PEDIGREE.curie('familyId'),
                   model_uri=PHENOPACKETS.person__familyId, domain=None, range=str)

slots.person__individualId = Slot(uri=PEDIGREE.individualId, name="person__individualId", curie=PEDIGREE.curie('individualId'),
                   model_uri=PHENOPACKETS.person__individualId, domain=None, range=str)

slots.person__maternalId = Slot(uri=PEDIGREE.maternalId, name="person__maternalId", curie=PEDIGREE.curie('maternalId'),
                   model_uri=PHENOPACKETS.person__maternalId, domain=None, range=str)

slots.person__paternalId = Slot(uri=PEDIGREE.paternalId, name="person__paternalId", curie=PEDIGREE.curie('paternalId'),
                   model_uri=PHENOPACKETS.person__paternalId, domain=None, range=str)

slots.person__sex = Slot(uri=PEDIGREE.sex, name="person__sex", curie=PEDIGREE.curie('sex'),
                   model_uri=PHENOPACKETS.person__sex, domain=None, range=Optional[Union[str, "Sex"]])

slots.phenotypicFeature__description = Slot(uri=PHENOTYPIC_FEATURE.description, name="phenotypicFeature__description", curie=PHENOTYPIC_FEATURE.curie('description'),
                   model_uri=PHENOPACKETS.phenotypicFeature__description, domain=None, range=Optional[str])

slots.phenotypicFeature__evidence = Slot(uri=PHENOTYPIC_FEATURE.evidence, name="phenotypicFeature__evidence", curie=PHENOTYPIC_FEATURE.curie('evidence'),
                   model_uri=PHENOPACKETS.phenotypicFeature__evidence, domain=None, range=Optional[Union[Union[dict, Evidence], list[Union[dict, Evidence]]]])

slots.phenotypicFeature__excluded = Slot(uri=PHENOTYPIC_FEATURE.excluded, name="phenotypicFeature__excluded", curie=PHENOTYPIC_FEATURE.curie('excluded'),
                   model_uri=PHENOPACKETS.phenotypicFeature__excluded, domain=None, range=Optional[Union[bool, Bool]])

slots.phenotypicFeature__modifiers = Slot(uri=PHENOTYPIC_FEATURE.modifiers, name="phenotypicFeature__modifiers", curie=PHENOTYPIC_FEATURE.curie('modifiers'),
                   model_uri=PHENOPACKETS.phenotypicFeature__modifiers, domain=None, range=Optional[Union[dict[Union[str, OntologyClassId], Union[dict, OntologyClass]], list[Union[dict, OntologyClass]]]])

slots.phenotypicFeature__onset = Slot(uri=PHENOTYPIC_FEATURE.onset, name="phenotypicFeature__onset", curie=PHENOTYPIC_FEATURE.curie('onset'),
                   model_uri=PHENOPACKETS.phenotypicFeature__onset, domain=None, range=Optional[Union[dict, TimeElement]])

slots.phenotypicFeature__resolution = Slot(uri=PHENOTYPIC_FEATURE.resolution, name="phenotypicFeature__resolution", curie=PHENOTYPIC_FEATURE.curie('resolution'),
                   model_uri=PHENOPACKETS.phenotypicFeature__resolution, domain=None, range=Optional[Union[dict, TimeElement]])

slots.phenotypicFeature__severity = Slot(uri=PHENOTYPIC_FEATURE.severity, name="phenotypicFeature__severity", curie=PHENOTYPIC_FEATURE.curie('severity'),
                   model_uri=PHENOPACKETS.phenotypicFeature__severity, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.phenotypicFeature__type = Slot(uri=PHENOTYPIC_FEATURE.type, name="phenotypicFeature__type", curie=PHENOTYPIC_FEATURE.curie('type'),
                   model_uri=PHENOPACKETS.phenotypicFeature__type, domain=None, range=Union[dict, OntologyClass])

slots.timestamp__nanos = Slot(uri=TIMESTAMP.nanos, name="timestamp__nanos", curie=TIMESTAMP.curie('nanos'),
                   model_uri=PHENOPACKETS.timestamp__nanos, domain=None, range=Optional[int])

slots.timestamp__seconds = Slot(uri=TIMESTAMP.seconds, name="timestamp__seconds", curie=TIMESTAMP.curie('seconds'),
                   model_uri=PHENOPACKETS.timestamp__seconds, domain=None, range=Optional[int])

slots.expression__syntax = Slot(uri=VRSATILE.syntax, name="expression__syntax", curie=VRSATILE.curie('syntax'),
                   model_uri=PHENOPACKETS.expression__syntax, domain=None, range=str)

slots.expression__value = Slot(uri=VRSATILE.value, name="expression__value", curie=VRSATILE.curie('value'),
                   model_uri=PHENOPACKETS.expression__value, domain=None, range=str)

slots.expression__version = Slot(uri=VRSATILE.version, name="expression__version", curie=VRSATILE.curie('version'),
                   model_uri=PHENOPACKETS.expression__version, domain=None, range=Optional[str])

slots.extension__name = Slot(uri=VRSATILE.name, name="extension__name", curie=VRSATILE.curie('name'),
                   model_uri=PHENOPACKETS.extension__name, domain=None, range=str)

slots.extension__value = Slot(uri=VRSATILE.value, name="extension__value", curie=VRSATILE.curie('value'),
                   model_uri=PHENOPACKETS.extension__value, domain=None, range=Union[str, list[str]])

slots.geneDescriptor__alternateIds = Slot(uri=VRSATILE.alternateIds, name="geneDescriptor__alternateIds", curie=VRSATILE.curie('alternateIds'),
                   model_uri=PHENOPACKETS.geneDescriptor__alternateIds, domain=None, range=Optional[Union[str, list[str]]])

slots.geneDescriptor__alternateSymbols = Slot(uri=VRSATILE.alternateSymbols, name="geneDescriptor__alternateSymbols", curie=VRSATILE.curie('alternateSymbols'),
                   model_uri=PHENOPACKETS.geneDescriptor__alternateSymbols, domain=None, range=Optional[Union[str, list[str]]])

slots.geneDescriptor__description = Slot(uri=VRSATILE.description, name="geneDescriptor__description", curie=VRSATILE.curie('description'),
                   model_uri=PHENOPACKETS.geneDescriptor__description, domain=None, range=Optional[str])

slots.geneDescriptor__symbol = Slot(uri=VRSATILE.symbol, name="geneDescriptor__symbol", curie=VRSATILE.curie('symbol'),
                   model_uri=PHENOPACKETS.geneDescriptor__symbol, domain=None, range=str)

slots.geneDescriptor__valueId = Slot(uri=VRSATILE.valueId, name="geneDescriptor__valueId", curie=VRSATILE.curie('valueId'),
                   model_uri=PHENOPACKETS.geneDescriptor__valueId, domain=None, range=str)

slots.geneDescriptor__xrefs = Slot(uri=VRSATILE.xrefs, name="geneDescriptor__xrefs", curie=VRSATILE.curie('xrefs'),
                   model_uri=PHENOPACKETS.geneDescriptor__xrefs, domain=None, range=Optional[Union[str, list[str]]])

slots.variationDescriptor__allelicState = Slot(uri=VRSATILE.allelicState, name="variationDescriptor__allelicState", curie=VRSATILE.curie('allelicState'),
                   model_uri=PHENOPACKETS.variationDescriptor__allelicState, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.variationDescriptor__alternateLabels = Slot(uri=VRSATILE.alternateLabels, name="variationDescriptor__alternateLabels", curie=VRSATILE.curie('alternateLabels'),
                   model_uri=PHENOPACKETS.variationDescriptor__alternateLabels, domain=None, range=Optional[Union[str, list[str]]])

slots.variationDescriptor__description = Slot(uri=VRSATILE.description, name="variationDescriptor__description", curie=VRSATILE.curie('description'),
                   model_uri=PHENOPACKETS.variationDescriptor__description, domain=None, range=Optional[str])

slots.variationDescriptor__expressions = Slot(uri=VRSATILE.expressions, name="variationDescriptor__expressions", curie=VRSATILE.curie('expressions'),
                   model_uri=PHENOPACKETS.variationDescriptor__expressions, domain=None, range=Optional[Union[Union[dict, Expression], list[Union[dict, Expression]]]])

slots.variationDescriptor__extensions = Slot(uri=VRSATILE.extensions, name="variationDescriptor__extensions", curie=VRSATILE.curie('extensions'),
                   model_uri=PHENOPACKETS.variationDescriptor__extensions, domain=None, range=Optional[Union[Union[dict, Extension], list[Union[dict, Extension]]]])

slots.variationDescriptor__geneContext = Slot(uri=VRSATILE.geneContext, name="variationDescriptor__geneContext", curie=VRSATILE.curie('geneContext'),
                   model_uri=PHENOPACKETS.variationDescriptor__geneContext, domain=None, range=Optional[Union[dict, GeneDescriptor]])

slots.variationDescriptor__id = Slot(uri=VRSATILE.id, name="variationDescriptor__id", curie=VRSATILE.curie('id'),
                   model_uri=PHENOPACKETS.variationDescriptor__id, domain=None, range=str)

slots.variationDescriptor__label = Slot(uri=VRSATILE.label, name="variationDescriptor__label", curie=VRSATILE.curie('label'),
                   model_uri=PHENOPACKETS.variationDescriptor__label, domain=None, range=Optional[str])

slots.variationDescriptor__moleculeContext = Slot(uri=VRSATILE.moleculeContext, name="variationDescriptor__moleculeContext", curie=VRSATILE.curie('moleculeContext'),
                   model_uri=PHENOPACKETS.variationDescriptor__moleculeContext, domain=None, range=Optional[Union[str, "MoleculeContext"]])

slots.variationDescriptor__structuralType = Slot(uri=VRSATILE.structuralType, name="variationDescriptor__structuralType", curie=VRSATILE.curie('structuralType'),
                   model_uri=PHENOPACKETS.variationDescriptor__structuralType, domain=None, range=Optional[Union[dict, OntologyClass]])

slots.variationDescriptor__variation = Slot(uri=VRSATILE.variation, name="variationDescriptor__variation", curie=VRSATILE.curie('variation'),
                   model_uri=PHENOPACKETS.variationDescriptor__variation, domain=None, range=Optional[Union[dict, Variation]])

slots.variationDescriptor__vcfRecord = Slot(uri=VRSATILE.vcfRecord, name="variationDescriptor__vcfRecord", curie=VRSATILE.curie('vcfRecord'),
                   model_uri=PHENOPACKETS.variationDescriptor__vcfRecord, domain=None, range=Optional[Union[dict, VcfRecord]])

slots.variationDescriptor__vrsRefAlleleSeq = Slot(uri=VRSATILE.vrsRefAlleleSeq, name="variationDescriptor__vrsRefAlleleSeq", curie=VRSATILE.curie('vrsRefAlleleSeq'),
                   model_uri=PHENOPACKETS.variationDescriptor__vrsRefAlleleSeq, domain=None, range=Optional[str])

slots.variationDescriptor__xrefs = Slot(uri=VRSATILE.xrefs, name="variationDescriptor__xrefs", curie=VRSATILE.curie('xrefs'),
                   model_uri=PHENOPACKETS.variationDescriptor__xrefs, domain=None, range=Optional[Union[str, list[str]]])

slots.vcfRecord__alt = Slot(uri=VRSATILE.alt, name="vcfRecord__alt", curie=VRSATILE.curie('alt'),
                   model_uri=PHENOPACKETS.vcfRecord__alt, domain=None, range=str)

slots.vcfRecord__chrom = Slot(uri=VRSATILE.chrom, name="vcfRecord__chrom", curie=VRSATILE.curie('chrom'),
                   model_uri=PHENOPACKETS.vcfRecord__chrom, domain=None, range=str)

slots.vcfRecord__filter = Slot(uri=VRSATILE.filter, name="vcfRecord__filter", curie=VRSATILE.curie('filter'),
                   model_uri=PHENOPACKETS.vcfRecord__filter, domain=None, range=Optional[str])

slots.vcfRecord__genomeAssembly = Slot(uri=VRSATILE.genomeAssembly, name="vcfRecord__genomeAssembly", curie=VRSATILE.curie('genomeAssembly'),
                   model_uri=PHENOPACKETS.vcfRecord__genomeAssembly, domain=None, range=str)

slots.vcfRecord__id = Slot(uri=VRSATILE.id, name="vcfRecord__id", curie=VRSATILE.curie('id'),
                   model_uri=PHENOPACKETS.vcfRecord__id, domain=None, range=Optional[str])

slots.vcfRecord__info = Slot(uri=VRSATILE.info, name="vcfRecord__info", curie=VRSATILE.curie('info'),
                   model_uri=PHENOPACKETS.vcfRecord__info, domain=None, range=Optional[str])

slots.vcfRecord__pos = Slot(uri=VRSATILE.pos, name="vcfRecord__pos", curie=VRSATILE.curie('pos'),
                   model_uri=PHENOPACKETS.vcfRecord__pos, domain=None, range=int)

slots.vcfRecord__qual = Slot(uri=VRSATILE.qual, name="vcfRecord__qual", curie=VRSATILE.curie('qual'),
                   model_uri=PHENOPACKETS.vcfRecord__qual, domain=None, range=Optional[str])

slots.vcfRecord__ref = Slot(uri=VRSATILE.ref, name="vcfRecord__ref", curie=VRSATILE.curie('ref'),
                   model_uri=PHENOPACKETS.vcfRecord__ref, domain=None, range=str)

slots.any__typeUrl = Slot(uri=ANY_NS.typeUrl, name="any__typeUrl", curie=ANY_NS.curie('typeUrl'),
                   model_uri=PHENOPACKETS.any__typeUrl, domain=None, range=Optional[str])

slots.any__value = Slot(uri=ANY_NS.value, name="any__value", curie=ANY_NS.curie('value'),
                   model_uri=PHENOPACKETS.any__value, domain=None, range=Optional[str])

slots.abundance__copyNumber = Slot(uri=VRS.copyNumber, name="abundance__copyNumber", curie=VRS.curie('copyNumber'),
                   model_uri=PHENOPACKETS.abundance__copyNumber, domain=None, range=Optional[Union[dict, CopyNumber]])

slots.allele__Id = Slot(uri=VRS.Id, name="allele__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.allele__Id, domain=None, range=Optional[str])

slots.allele__chromosomeLocation = Slot(uri=VRS.chromosomeLocation, name="allele__chromosomeLocation", curie=VRS.curie('chromosomeLocation'),
                   model_uri=PHENOPACKETS.allele__chromosomeLocation, domain=None, range=Optional[Union[dict, ChromosomeLocation]])

slots.allele__curie = Slot(uri=VRS.curie, name="allele__curie", curie=VRS.curie('curie'),
                   model_uri=PHENOPACKETS.allele__curie, domain=None, range=Optional[str])

slots.allele__derivedSequenceExpression = Slot(uri=VRS.derivedSequenceExpression, name="allele__derivedSequenceExpression", curie=VRS.curie('derivedSequenceExpression'),
                   model_uri=PHENOPACKETS.allele__derivedSequenceExpression, domain=None, range=Optional[Union[dict, DerivedSequenceExpression]])

slots.allele__literalSequenceExpression = Slot(uri=VRS.literalSequenceExpression, name="allele__literalSequenceExpression", curie=VRS.curie('literalSequenceExpression'),
                   model_uri=PHENOPACKETS.allele__literalSequenceExpression, domain=None, range=Optional[Union[dict, LiteralSequenceExpression]])

slots.allele__repeatedSequenceExpression = Slot(uri=VRS.repeatedSequenceExpression, name="allele__repeatedSequenceExpression", curie=VRS.curie('repeatedSequenceExpression'),
                   model_uri=PHENOPACKETS.allele__repeatedSequenceExpression, domain=None, range=Optional[Union[dict, RepeatedSequenceExpression]])

slots.allele__sequenceLocation = Slot(uri=VRS.sequenceLocation, name="allele__sequenceLocation", curie=VRS.curie('sequenceLocation'),
                   model_uri=PHENOPACKETS.allele__sequenceLocation, domain=None, range=Optional[Union[dict, SequenceLocation]])

slots.allele__sequenceState = Slot(uri=VRS.sequenceState, name="allele__sequenceState", curie=VRS.curie('sequenceState'),
                   model_uri=PHENOPACKETS.allele__sequenceState, domain=None, range=Optional[Union[dict, SequenceState]])

slots.chromosomeLocation__Id = Slot(uri=VRS.Id, name="chromosomeLocation__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.chromosomeLocation__Id, domain=None, range=Optional[str])

slots.chromosomeLocation__chr = Slot(uri=VRS.chr, name="chromosomeLocation__chr", curie=VRS.curie('chr'),
                   model_uri=PHENOPACKETS.chromosomeLocation__chr, domain=None, range=Optional[str])

slots.chromosomeLocation__interval = Slot(uri=VRS.interval, name="chromosomeLocation__interval", curie=VRS.curie('interval'),
                   model_uri=PHENOPACKETS.chromosomeLocation__interval, domain=None, range=Optional[Union[dict, CytobandInterval]])

slots.chromosomeLocation__speciesId = Slot(uri=VRS.speciesId, name="chromosomeLocation__speciesId", curie=VRS.curie('speciesId'),
                   model_uri=PHENOPACKETS.chromosomeLocation__speciesId, domain=None, range=Optional[str])

slots.copyNumber__Id = Slot(uri=VRS.Id, name="copyNumber__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.copyNumber__Id, domain=None, range=Optional[str])

slots.copyNumber__allele = Slot(uri=VRS.allele, name="copyNumber__allele", curie=VRS.curie('allele'),
                   model_uri=PHENOPACKETS.copyNumber__allele, domain=None, range=Optional[Union[dict, Allele]])

slots.copyNumber__curie = Slot(uri=VRS.curie, name="copyNumber__curie", curie=VRS.curie('curie'),
                   model_uri=PHENOPACKETS.copyNumber__curie, domain=None, range=Optional[str])

slots.copyNumber__definiteRange = Slot(uri=VRS.definiteRange, name="copyNumber__definiteRange", curie=VRS.curie('definiteRange'),
                   model_uri=PHENOPACKETS.copyNumber__definiteRange, domain=None, range=Optional[Union[dict, DefiniteRange]])

slots.copyNumber__derivedSequenceExpression = Slot(uri=VRS.derivedSequenceExpression, name="copyNumber__derivedSequenceExpression", curie=VRS.curie('derivedSequenceExpression'),
                   model_uri=PHENOPACKETS.copyNumber__derivedSequenceExpression, domain=None, range=Optional[Union[dict, DerivedSequenceExpression]])

slots.copyNumber__gene = Slot(uri=VRS.gene, name="copyNumber__gene", curie=VRS.curie('gene'),
                   model_uri=PHENOPACKETS.copyNumber__gene, domain=None, range=Optional[Union[dict, Gene]])

slots.copyNumber__haplotype = Slot(uri=VRS.haplotype, name="copyNumber__haplotype", curie=VRS.curie('haplotype'),
                   model_uri=PHENOPACKETS.copyNumber__haplotype, domain=None, range=Optional[Union[dict, Haplotype]])

slots.copyNumber__indefiniteRange = Slot(uri=VRS.indefiniteRange, name="copyNumber__indefiniteRange", curie=VRS.curie('indefiniteRange'),
                   model_uri=PHENOPACKETS.copyNumber__indefiniteRange, domain=None, range=Optional[Union[dict, IndefiniteRange]])

slots.copyNumber__literalSequenceExpression = Slot(uri=VRS.literalSequenceExpression, name="copyNumber__literalSequenceExpression", curie=VRS.curie('literalSequenceExpression'),
                   model_uri=PHENOPACKETS.copyNumber__literalSequenceExpression, domain=None, range=Optional[Union[dict, LiteralSequenceExpression]])

slots.copyNumber__number = Slot(uri=VRS.number, name="copyNumber__number", curie=VRS.curie('number'),
                   model_uri=PHENOPACKETS.copyNumber__number, domain=None, range=Optional[Union[dict, Number]])

slots.copyNumber__repeatedSequenceExpression = Slot(uri=VRS.repeatedSequenceExpression, name="copyNumber__repeatedSequenceExpression", curie=VRS.curie('repeatedSequenceExpression'),
                   model_uri=PHENOPACKETS.copyNumber__repeatedSequenceExpression, domain=None, range=Optional[Union[dict, RepeatedSequenceExpression]])

slots.cytobandInterval__end = Slot(uri=VRS.end, name="cytobandInterval__end", curie=VRS.curie('end'),
                   model_uri=PHENOPACKETS.cytobandInterval__end, domain=None, range=Optional[str])

slots.cytobandInterval__start = Slot(uri=VRS.start, name="cytobandInterval__start", curie=VRS.curie('start'),
                   model_uri=PHENOPACKETS.cytobandInterval__start, domain=None, range=Optional[str])

slots.definiteRange__max = Slot(uri=VRS.max, name="definiteRange__max", curie=VRS.curie('max'),
                   model_uri=PHENOPACKETS.definiteRange__max, domain=None, range=Optional[int])

slots.definiteRange__min = Slot(uri=VRS.min, name="definiteRange__min", curie=VRS.curie('min'),
                   model_uri=PHENOPACKETS.definiteRange__min, domain=None, range=Optional[int])

slots.derivedSequenceExpression__location = Slot(uri=VRS.location, name="derivedSequenceExpression__location", curie=VRS.curie('location'),
                   model_uri=PHENOPACKETS.derivedSequenceExpression__location, domain=None, range=Optional[Union[dict, SequenceLocation]])

slots.derivedSequenceExpression__reverseComplement = Slot(uri=VRS.reverseComplement, name="derivedSequenceExpression__reverseComplement", curie=VRS.curie('reverseComplement'),
                   model_uri=PHENOPACKETS.derivedSequenceExpression__reverseComplement, domain=None, range=Optional[Union[bool, Bool]])

slots.feature__gene = Slot(uri=VRS.gene, name="feature__gene", curie=VRS.curie('gene'),
                   model_uri=PHENOPACKETS.feature__gene, domain=None, range=Optional[Union[dict, Gene]])

slots.gene__geneId = Slot(uri=VRS.geneId, name="gene__geneId", curie=VRS.curie('geneId'),
                   model_uri=PHENOPACKETS.gene__geneId, domain=None, range=Optional[str])

slots.haplotype__Id = Slot(uri=VRS.Id, name="haplotype__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.haplotype__Id, domain=None, range=Optional[str])

slots.haplotype__members = Slot(uri=VRS.members, name="haplotype__members", curie=VRS.curie('members'),
                   model_uri=PHENOPACKETS.haplotype__members, domain=None, range=Optional[Union[Union[dict, HaplotypeMember], list[Union[dict, HaplotypeMember]]]])

slots.haplotypeMember__allele = Slot(uri=VRS.allele, name="haplotypeMember__allele", curie=VRS.curie('allele'),
                   model_uri=PHENOPACKETS.haplotypeMember__allele, domain=None, range=Optional[Union[dict, Allele]])

slots.haplotypeMember__curie = Slot(uri=VRS.curie, name="haplotypeMember__curie", curie=VRS.curie('curie'),
                   model_uri=PHENOPACKETS.haplotypeMember__curie, domain=None, range=Optional[str])

slots.indefiniteRange__comparator = Slot(uri=VRS.comparator, name="indefiniteRange__comparator", curie=VRS.curie('comparator'),
                   model_uri=PHENOPACKETS.indefiniteRange__comparator, domain=None, range=Optional[str])

slots.indefiniteRange__value = Slot(uri=VRS.value, name="indefiniteRange__value", curie=VRS.curie('value'),
                   model_uri=PHENOPACKETS.indefiniteRange__value, domain=None, range=Optional[int])

slots.literalSequenceExpression__sequence = Slot(uri=VRS.sequence, name="literalSequenceExpression__sequence", curie=VRS.curie('sequence'),
                   model_uri=PHENOPACKETS.literalSequenceExpression__sequence, domain=None, range=Optional[str])

slots.location__chromosomeLocation = Slot(uri=VRS.chromosomeLocation, name="location__chromosomeLocation", curie=VRS.curie('chromosomeLocation'),
                   model_uri=PHENOPACKETS.location__chromosomeLocation, domain=None, range=Optional[Union[dict, ChromosomeLocation]])

slots.location__sequenceLocation = Slot(uri=VRS.sequenceLocation, name="location__sequenceLocation", curie=VRS.curie('sequenceLocation'),
                   model_uri=PHENOPACKETS.location__sequenceLocation, domain=None, range=Optional[Union[dict, SequenceLocation]])

slots.molecularVariation__allele = Slot(uri=VRS.allele, name="molecularVariation__allele", curie=VRS.curie('allele'),
                   model_uri=PHENOPACKETS.molecularVariation__allele, domain=None, range=Optional[Union[dict, Allele]])

slots.molecularVariation__haplotype = Slot(uri=VRS.haplotype, name="molecularVariation__haplotype", curie=VRS.curie('haplotype'),
                   model_uri=PHENOPACKETS.molecularVariation__haplotype, domain=None, range=Optional[Union[dict, Haplotype]])

slots.number__value = Slot(uri=VRS.value, name="number__value", curie=VRS.curie('value'),
                   model_uri=PHENOPACKETS.number__value, domain=None, range=Optional[int])

slots.repeatedSequenceExpression__definiteRange = Slot(uri=VRS.definiteRange, name="repeatedSequenceExpression__definiteRange", curie=VRS.curie('definiteRange'),
                   model_uri=PHENOPACKETS.repeatedSequenceExpression__definiteRange, domain=None, range=Optional[Union[dict, DefiniteRange]])

slots.repeatedSequenceExpression__derivedSequenceExpression = Slot(uri=VRS.derivedSequenceExpression, name="repeatedSequenceExpression__derivedSequenceExpression", curie=VRS.curie('derivedSequenceExpression'),
                   model_uri=PHENOPACKETS.repeatedSequenceExpression__derivedSequenceExpression, domain=None, range=Optional[Union[dict, DerivedSequenceExpression]])

slots.repeatedSequenceExpression__indefiniteRange = Slot(uri=VRS.indefiniteRange, name="repeatedSequenceExpression__indefiniteRange", curie=VRS.curie('indefiniteRange'),
                   model_uri=PHENOPACKETS.repeatedSequenceExpression__indefiniteRange, domain=None, range=Optional[Union[dict, IndefiniteRange]])

slots.repeatedSequenceExpression__literalSequenceExpression = Slot(uri=VRS.literalSequenceExpression, name="repeatedSequenceExpression__literalSequenceExpression", curie=VRS.curie('literalSequenceExpression'),
                   model_uri=PHENOPACKETS.repeatedSequenceExpression__literalSequenceExpression, domain=None, range=Optional[Union[dict, LiteralSequenceExpression]])

slots.repeatedSequenceExpression__number = Slot(uri=VRS.number, name="repeatedSequenceExpression__number", curie=VRS.curie('number'),
                   model_uri=PHENOPACKETS.repeatedSequenceExpression__number, domain=None, range=Optional[Union[dict, Number]])

slots.sequenceExpression__derivedSequenceExpression = Slot(uri=VRS.derivedSequenceExpression, name="sequenceExpression__derivedSequenceExpression", curie=VRS.curie('derivedSequenceExpression'),
                   model_uri=PHENOPACKETS.sequenceExpression__derivedSequenceExpression, domain=None, range=Optional[Union[dict, DerivedSequenceExpression]])

slots.sequenceExpression__literalSequenceExpression = Slot(uri=VRS.literalSequenceExpression, name="sequenceExpression__literalSequenceExpression", curie=VRS.curie('literalSequenceExpression'),
                   model_uri=PHENOPACKETS.sequenceExpression__literalSequenceExpression, domain=None, range=Optional[Union[dict, LiteralSequenceExpression]])

slots.sequenceExpression__repeatedSequenceExpression = Slot(uri=VRS.repeatedSequenceExpression, name="sequenceExpression__repeatedSequenceExpression", curie=VRS.curie('repeatedSequenceExpression'),
                   model_uri=PHENOPACKETS.sequenceExpression__repeatedSequenceExpression, domain=None, range=Optional[Union[dict, RepeatedSequenceExpression]])

slots.sequenceInterval__endDefiniteRange = Slot(uri=VRS.endDefiniteRange, name="sequenceInterval__endDefiniteRange", curie=VRS.curie('endDefiniteRange'),
                   model_uri=PHENOPACKETS.sequenceInterval__endDefiniteRange, domain=None, range=Optional[Union[dict, DefiniteRange]])

slots.sequenceInterval__endIndefiniteRange = Slot(uri=VRS.endIndefiniteRange, name="sequenceInterval__endIndefiniteRange", curie=VRS.curie('endIndefiniteRange'),
                   model_uri=PHENOPACKETS.sequenceInterval__endIndefiniteRange, domain=None, range=Optional[Union[dict, IndefiniteRange]])

slots.sequenceInterval__endNumber = Slot(uri=VRS.endNumber, name="sequenceInterval__endNumber", curie=VRS.curie('endNumber'),
                   model_uri=PHENOPACKETS.sequenceInterval__endNumber, domain=None, range=Optional[Union[dict, Number]])

slots.sequenceInterval__startDefiniteRange = Slot(uri=VRS.startDefiniteRange, name="sequenceInterval__startDefiniteRange", curie=VRS.curie('startDefiniteRange'),
                   model_uri=PHENOPACKETS.sequenceInterval__startDefiniteRange, domain=None, range=Optional[Union[dict, DefiniteRange]])

slots.sequenceInterval__startIndefiniteRange = Slot(uri=VRS.startIndefiniteRange, name="sequenceInterval__startIndefiniteRange", curie=VRS.curie('startIndefiniteRange'),
                   model_uri=PHENOPACKETS.sequenceInterval__startIndefiniteRange, domain=None, range=Optional[Union[dict, IndefiniteRange]])

slots.sequenceInterval__startNumber = Slot(uri=VRS.startNumber, name="sequenceInterval__startNumber", curie=VRS.curie('startNumber'),
                   model_uri=PHENOPACKETS.sequenceInterval__startNumber, domain=None, range=Optional[Union[dict, Number]])

slots.sequenceLocation__Id = Slot(uri=VRS.Id, name="sequenceLocation__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.sequenceLocation__Id, domain=None, range=Optional[str])

slots.sequenceLocation__sequenceId = Slot(uri=VRS.sequenceId, name="sequenceLocation__sequenceId", curie=VRS.curie('sequenceId'),
                   model_uri=PHENOPACKETS.sequenceLocation__sequenceId, domain=None, range=Optional[str])

slots.sequenceLocation__sequenceInterval = Slot(uri=VRS.sequenceInterval, name="sequenceLocation__sequenceInterval", curie=VRS.curie('sequenceInterval'),
                   model_uri=PHENOPACKETS.sequenceLocation__sequenceInterval, domain=None, range=Optional[Union[dict, SequenceInterval]])

slots.sequenceLocation__simpleInterval = Slot(uri=VRS.simpleInterval, name="sequenceLocation__simpleInterval", curie=VRS.curie('simpleInterval'),
                   model_uri=PHENOPACKETS.sequenceLocation__simpleInterval, domain=None, range=Optional[Union[dict, SimpleInterval]])

slots.sequenceState__sequence = Slot(uri=VRS.sequence, name="sequenceState__sequence", curie=VRS.curie('sequence'),
                   model_uri=PHENOPACKETS.sequenceState__sequence, domain=None, range=Optional[str])

slots.simpleInterval__end = Slot(uri=VRS.end, name="simpleInterval__end", curie=VRS.curie('end'),
                   model_uri=PHENOPACKETS.simpleInterval__end, domain=None, range=Optional[int])

slots.simpleInterval__start = Slot(uri=VRS.start, name="simpleInterval__start", curie=VRS.curie('start'),
                   model_uri=PHENOPACKETS.simpleInterval__start, domain=None, range=Optional[int])

slots.systemicVariation__copyNumber = Slot(uri=VRS.copyNumber, name="systemicVariation__copyNumber", curie=VRS.curie('copyNumber'),
                   model_uri=PHENOPACKETS.systemicVariation__copyNumber, domain=None, range=Optional[Union[dict, CopyNumber]])

slots.text__Id = Slot(uri=VRS.Id, name="text__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.text__Id, domain=None, range=Optional[str])

slots.text__definition = Slot(uri=VRS.definition, name="text__definition", curie=VRS.curie('definition'),
                   model_uri=PHENOPACKETS.text__definition, domain=None, range=Optional[str])

slots.utilityVariation__text = Slot(uri=VRS.text, name="utilityVariation__text", curie=VRS.curie('text'),
                   model_uri=PHENOPACKETS.utilityVariation__text, domain=None, range=Optional[Union[dict, Text]])

slots.utilityVariation__variationSet = Slot(uri=VRS.variationSet, name="utilityVariation__variationSet", curie=VRS.curie('variationSet'),
                   model_uri=PHENOPACKETS.utilityVariation__variationSet, domain=None, range=Optional[Union[dict, VariationSet]])

slots.variation__allele = Slot(uri=VRS.allele, name="variation__allele", curie=VRS.curie('allele'),
                   model_uri=PHENOPACKETS.variation__allele, domain=None, range=Optional[Union[dict, Allele]])

slots.variation__copyNumber = Slot(uri=VRS.copyNumber, name="variation__copyNumber", curie=VRS.curie('copyNumber'),
                   model_uri=PHENOPACKETS.variation__copyNumber, domain=None, range=Optional[Union[dict, CopyNumber]])

slots.variation__haplotype = Slot(uri=VRS.haplotype, name="variation__haplotype", curie=VRS.curie('haplotype'),
                   model_uri=PHENOPACKETS.variation__haplotype, domain=None, range=Optional[Union[dict, Haplotype]])

slots.variation__text = Slot(uri=VRS.text, name="variation__text", curie=VRS.curie('text'),
                   model_uri=PHENOPACKETS.variation__text, domain=None, range=Optional[Union[dict, Text]])

slots.variation__variationSet = Slot(uri=VRS.variationSet, name="variation__variationSet", curie=VRS.curie('variationSet'),
                   model_uri=PHENOPACKETS.variation__variationSet, domain=None, range=Optional[Union[dict, VariationSet]])

slots.variationSet__Id = Slot(uri=VRS.Id, name="variationSet__Id", curie=VRS.curie('Id'),
                   model_uri=PHENOPACKETS.variationSet__Id, domain=None, range=Optional[str])

slots.variationSet__members = Slot(uri=VRS.members, name="variationSet__members", curie=VRS.curie('members'),
                   model_uri=PHENOPACKETS.variationSet__members, domain=None, range=Optional[Union[Union[dict, VariationSetMember], list[Union[dict, VariationSetMember]]]])

slots.variationSetMember__allele = Slot(uri=VRS.allele, name="variationSetMember__allele", curie=VRS.curie('allele'),
                   model_uri=PHENOPACKETS.variationSetMember__allele, domain=None, range=Optional[Union[dict, Allele]])

slots.variationSetMember__copyNumber = Slot(uri=VRS.copyNumber, name="variationSetMember__copyNumber", curie=VRS.curie('copyNumber'),
                   model_uri=PHENOPACKETS.variationSetMember__copyNumber, domain=None, range=Optional[Union[dict, CopyNumber]])

slots.variationSetMember__curie = Slot(uri=VRS.curie, name="variationSetMember__curie", curie=VRS.curie('curie'),
                   model_uri=PHENOPACKETS.variationSetMember__curie, domain=None, range=Optional[str])

slots.variationSetMember__haplotype = Slot(uri=VRS.haplotype, name="variationSetMember__haplotype", curie=VRS.curie('haplotype'),
                   model_uri=PHENOPACKETS.variationSetMember__haplotype, domain=None, range=Optional[Union[dict, Haplotype]])

slots.variationSetMember__text = Slot(uri=VRS.text, name="variationSetMember__text", curie=VRS.curie('text'),
                   model_uri=PHENOPACKETS.variationSetMember__text, domain=None, range=Optional[Union[dict, Text]])

slots.variationSetMember__variationSet = Slot(uri=VRS.variationSet, name="variationSetMember__variationSet", curie=VRS.curie('variationSet'),
                   model_uri=PHENOPACKETS.variationSetMember__variationSet, domain=None, range=Optional[Union[dict, VariationSet]])
