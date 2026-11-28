# Generated from CalcPlus.g4 by ANTLR 4.13.1
from antlr4 import *
if "." in __name__:
    from .CalcPlusParser import CalcPlusParser
else:
    from CalcPlusParser import CalcPlusParser

# This class defines a complete generic visitor for a parse tree produced by CalcPlusParser.

class CalcPlusVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by CalcPlusParser#program.
    def visitProgram(self, ctx:CalcPlusParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#funcDef.
    def visitFuncDef(self, ctx:CalcPlusParser.FuncDefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#Declare.
    def visitDeclare(self, ctx:CalcPlusParser.DeclareContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#ExprAssign.
    def visitExprAssign(self, ctx:CalcPlusParser.ExprAssignContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#ExprStmt.
    def visitExprStmt(self, ctx:CalcPlusParser.ExprStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#IfElse.
    def visitIfElse(self, ctx:CalcPlusParser.IfElseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#StmtBlock.
    def visitStmtBlock(self, ctx:CalcPlusParser.StmtBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#Return.
    def visitReturn(self, ctx:CalcPlusParser.ReturnContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#FuncCall.
    def visitFuncCall(self, ctx:CalcPlusParser.FuncCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#MulDiv.
    def visitMulDiv(self, ctx:CalcPlusParser.MulDivContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#AddSub.
    def visitAddSub(self, ctx:CalcPlusParser.AddSubContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#Var.
    def visitVar(self, ctx:CalcPlusParser.VarContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#Parens.
    def visitParens(self, ctx:CalcPlusParser.ParensContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#Int.
    def visitInt(self, ctx:CalcPlusParser.IntContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#paramList.
    def visitParamList(self, ctx:CalcPlusParser.ParamListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#argList.
    def visitArgList(self, ctx:CalcPlusParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#cond.
    def visitCond(self, ctx:CalcPlusParser.CondContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by CalcPlusParser#block.
    def visitBlock(self, ctx:CalcPlusParser.BlockContext):
        return self.visitChildren(ctx)



del CalcPlusParser