# -*- coding: utf-8 -*-
# Opcao 2: Armações automáticas de pilares
import math

from Autodesk.Revit.DB import (
    Transaction,
    TransactionGroup,
    XYZ,
    Line,
    Reference,
    ReferenceArray,
    Options,
    Solid,
    PlanarFace,
    Plane,
    SketchPlane,
    Wall,
    Dimension,
    DimensionType,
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
)
from Autodesk.Revit.UI.Selection import ObjectType, ISelectionFilter
from Autodesk.Revit.Exceptions import OperationCanceledException
from pyrevit import forms, script
import config_modelo

uidoc = None
doc = None