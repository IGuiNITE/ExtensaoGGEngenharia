# -*- coding: utf-8 -*-
# Opção 3: Armações automáticas de estacas de fundação
import math

from Autodesk.Revit.DB import (
    Transaction,
    TransactionGroup,
    XYZ,
    Line,
    Reference,
    IndependentTag,
    TagOrientation,
    BuiltInCategory,
    BuiltInParameter,
    Element,
    FilteredElementCollector,
    LocationCurve,
    ViewType,
    UnitUtils,
    UnitTypeId,
    Plane,
    SketchPlane,
)
from pyrevit import forms, script

uidoc = None
doc = None