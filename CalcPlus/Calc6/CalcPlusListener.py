# Generated from CalcPlus.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .CalcPlusParser import CalcPlusParser
else:
    from CalcPlusParser import CalcPlusParser

# This class defines a complete listener for a parse tree produced by CalcPlusParser.
class CalcPlusListener(ParseTreeListener):

    # Enter a parse tree produced by CalcPlusParser#program.
    def enterProgram(self, ctx:CalcPlusParser.ProgramContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#program.
    def exitProgram(self, ctx:CalcPlusParser.ProgramContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#funcDef.
    def enterFuncDef(self, ctx:CalcPlusParser.FuncDefContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#funcDef.
    def exitFuncDef(self, ctx:CalcPlusParser.FuncDefContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#Declare.
    def enterDeclare(self, ctx:CalcPlusParser.DeclareContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#Declare.
    def exitDeclare(self, ctx:CalcPlusParser.DeclareContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#ExprAssign.
    def enterExprAssign(self, ctx:CalcPlusParser.ExprAssignContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#ExprAssign.
    def exitExprAssign(self, ctx:CalcPlusParser.ExprAssignContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#ExprStmt.
    def enterExprStmt(self, ctx:CalcPlusParser.ExprStmtContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#ExprStmt.
    def exitExprStmt(self, ctx:CalcPlusParser.ExprStmtContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#IfElse.
    def enterIfElse(self, ctx:CalcPlusParser.IfElseContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#IfElse.
    def exitIfElse(self, ctx:CalcPlusParser.IfElseContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#StmtBlock.
    def enterStmtBlock(self, ctx:CalcPlusParser.StmtBlockContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#StmtBlock.
    def exitStmtBlock(self, ctx:CalcPlusParser.StmtBlockContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#Return.
    def enterReturn(self, ctx:CalcPlusParser.ReturnContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#Return.
    def exitReturn(self, ctx:CalcPlusParser.ReturnContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#FuncCall.
    def enterFuncCall(self, ctx:CalcPlusParser.FuncCallContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#FuncCall.
    def exitFuncCall(self, ctx:CalcPlusParser.FuncCallContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#MulDiv.
    def enterMulDiv(self, ctx:CalcPlusParser.MulDivContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#MulDiv.
    def exitMulDiv(self, ctx:CalcPlusParser.MulDivContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#AddSub.
    def enterAddSub(self, ctx:CalcPlusParser.AddSubContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#AddSub.
    def exitAddSub(self, ctx:CalcPlusParser.AddSubContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#Var.
    def enterVar(self, ctx:CalcPlusParser.VarContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#Var.
    def exitVar(self, ctx:CalcPlusParser.VarContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#Parens.
    def enterParens(self, ctx:CalcPlusParser.ParensContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#Parens.
    def exitParens(self, ctx:CalcPlusParser.ParensContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#Int.
    def enterInt(self, ctx:CalcPlusParser.IntContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#Int.
    def exitInt(self, ctx:CalcPlusParser.IntContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#paramList.
    def enterParamList(self, ctx:CalcPlusParser.ParamListContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#paramList.
    def exitParamList(self, ctx:CalcPlusParser.ParamListContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#argList.
    def enterArgList(self, ctx:CalcPlusParser.ArgListContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#argList.
    def exitArgList(self, ctx:CalcPlusParser.ArgListContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#cond.
    def enterCond(self, ctx:CalcPlusParser.CondContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#cond.
    def exitCond(self, ctx:CalcPlusParser.CondContext):
        pass


    # Enter a parse tree produced by CalcPlusParser#block.
    def enterBlock(self, ctx:CalcPlusParser.BlockContext):
        pass

    # Exit a parse tree produced by CalcPlusParser#block.
    def exitBlock(self, ctx:CalcPlusParser.BlockContext):
        pass



del CalcPlusParser