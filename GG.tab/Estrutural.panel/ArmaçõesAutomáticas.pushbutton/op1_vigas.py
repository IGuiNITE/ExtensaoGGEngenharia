# -*- coding: utf-8 -*-
# Opção 1: armações automáticas de vigas (chamada pelo script.py)
# IMPORTS========================================================================
import math

from Autodesk.Revit.DB import (
    Transaction,
    TransactionGroup,
    XYZ,
    Line,
    Reference,
    IndependentTag,
    TagOrientation,
    LeaderEndCondition,
    BuiltInCategory,
    BuiltInParameter,
    Element,
    FilteredElementCollector,
    LocationCurve,
    ViewType,
    UnitUtils,
    UnitTypeId,
)
from pyrevit import forms, script
import config_modelo