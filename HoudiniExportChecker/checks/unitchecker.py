import maya.cmds as cmds
from houdini_export_checker.result import CheckResult, Judge

def unitchecker():
    unit = cmds.currentUnit(query=True,linear=True)
    result = []
    if(unit != "cm"):
        result.append(CheckResult(objname="Scene", checkitem="Unit", judge=Judge.WARNING, problem="The units isn't cm", fix="Please change the units to centimeters"))
    return result