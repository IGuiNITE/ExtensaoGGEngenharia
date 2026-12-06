# -*- coding: utf-8 -*-
__title__ = "Armações\nAutomáticas"
__doc__ = """Arma automaticamente diversos elementos estruturais"""
__author__ = "Guilherme Geraldo da Silva"

from pyrevit import forms, revit

# Submódulos com a lógica de cada opção
import op1_vigas
import op2_pilares
import op3_estacas

try:
    reload(op1_vigas)
    reload(op2_pilares)
    reload(op3_estacas)
except NameError:
    import importlib
    importlib.reload(op1_vigas)
    importlib.reload(op2_pilares)
    importlib.reload(op3_estacas)

doc = revit.doc
uidoc = revit.uidoc

OPCOES = {
    u"1. Vigas": op1_vigas,
    u"2. Pilares": op2_pilares,
    u"3. Estacas": op3_estacas,
}

def main():
    escolha = forms.CommandSwitchWindow.show(sorted(OPCOES.keys()), message=u"O que deseja anotar?")
    if not escolha: return
    OPCOES[escolha].executar(doc, uidoc)

if __name__ == "__main__":
    main()
