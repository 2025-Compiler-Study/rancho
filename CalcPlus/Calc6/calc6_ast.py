"""Calc-6 parse-tree to compact AST conversion (assignment #1)."""
from dataclasses import dataclass, fields


# 모든 AST 노드의 공통 부모: dataclass 필드에서 구조적 자식을 찾는다.
class AstNode:
    def children(self):
        """Structural AST children in source order; scalar metadata is omitted."""
        result = []
        for field in fields(self):
            value = getattr(self, field.name)
            if isinstance(value, AstNode):
                result.append(value)
            elif isinstance(value, list):
                result.extend(item for item in value if isinstance(item, AstNode))
        return tuple(result)


# 표현식과 문장을 구분하는 공통 부모 클래스.
class Expr(AstNode):
    pass


class Stmt(AstNode):
    pass


# AST는 문법의 구두점 대신 프로그램의 의미 있는 구조만 보관한다.
@dataclass
class Program(AstNode):
    # 프로그램에 정의된 함수별 AST를 소스 순서대로 보관한다.
    functions: list


@dataclass
class Parameter(AstNode):
    # 정의에 적힌 매개변수 이름. 문법상 자료형은 모두 int다.
    name: str


@dataclass
class Function(AstNode):
    # 함수 정의 하나의 이름, 반환형, 매개변수와 본문이다.
    name: str
    return_type: str
    parameters: list
    body: 'Block'


@dataclass
class Block(Stmt):
    statements: list


@dataclass
class Declare(Stmt):
    name: str


@dataclass
class Assign(Stmt):
    target: str
    value: Expr


@dataclass
class ExprStmt(Stmt):
    expression: Expr


@dataclass
class Return(Stmt):
    # return expr;은 표현식을, return;은 None을 보관한다.
    value: Expr | None


@dataclass
class IfElse(Stmt):
    condition: 'CompareExpr'
    then_block: Block
    else_block: Block | None = None


@dataclass
class CompareExpr(AstNode):
    op: str
    left: Expr
    right: Expr


@dataclass
class BinaryExpr(Expr):
    op: str
    left: Expr
    right: Expr


@dataclass
class IntLiteral(Expr):
    value: int


@dataclass
class VarRef(Expr):
    name: str


@dataclass
class Call(Expr):
    # read, write와 사용자 함수를 모두 같은 호출 노드로 표현한다.
    # arguments는 계산된 값이 아니라 순서대로 보관한 인자 표현식이다.
    name: str
    arguments: list


# ANTLR Parse Tree의 각 규칙을 대응하는 AST 노드로 변환한다.
class AstBuilder:
    """Build syntax only: validation and execution belong to later assignments."""
    # ctx.accept가 문법 규칙에 맞는 visit 메서드를 호출한다.
    def visit(self, ctx):
        return ctx.accept(self)

    def visitProgram(self, ctx):
        # 각 함수 정의를 개별 Function AST로 변환해 Program에 묶는다.
        return Program([self.visit(function) for function in ctx.funcDef()])

    # 매개변수는 이름을 보관하며, 생략된 반환형은 void로 표현한다.
    def visitFuncDef(self, ctx):
        parameters = ([Parameter(token.getText()) for token in ctx.paramList().IDENT()]
                      if ctx.paramList() else [])
        return Function(ctx.IDENT().getText(),
                        'int' if ctx.getChild(1).getText() == 'int' else 'void',
                        parameters, self.visit(ctx.block()))

    # 다중 선언이 반환하는 노드 목록을 블록의 문장 목록에 펼친다.
    def visitBlock(self, ctx):
        statements = []
        for statement in ctx.stmt():
            built = self.visit(statement)
            statements.extend(built if isinstance(built, list) else [built])
        return Block(statements)

    def visitDeclare(self, ctx):
        return [Declare(token.getText()) for token in ctx.IDENT()]

    def visitExprAssign(self, ctx):
        return Assign(ctx.IDENT().getText(), self.visit(ctx.expr()))

    def visitExprStmt(self, ctx):
        return ExprStmt(self.visit(ctx.expr()))

    def visitReturn(self, ctx):
        # 반환식이 있으면 재귀적으로 변환하고 없으면 None을 넣는다.
        return Return(self.visit(ctx.expr()) if ctx.expr() else None)

    def visitStmtBlock(self, ctx):
        return self.visit(ctx.block())

    def visitIfElse(self, ctx):
        return IfElse(self.visit(ctx.cond()), self.visit(ctx.thenBlock),
                      self.visit(ctx.elseBlock) if ctx.elseBlock else None)

    def visitCond(self, ctx):
        return CompareExpr(ctx.getChild(1).getText(), self.visit(ctx.expr(0)),
                           self.visit(ctx.expr(1)))

    def visitInt(self, ctx):
        return IntLiteral(int(ctx.INT().getText()))

    def visitVar(self, ctx):
        return VarRef(ctx.IDENT().getText())

    # 괄호는 파싱 시 우선순위를 정하므로 별도 AST 노드가 필요 없다.
    def visitParens(self, ctx):
        return self.visit(ctx.expr())

    def visitFuncCall(self, ctx):
        # 인자마다 AST를 만들고 호출 이름과 함께 저장한다.
        # 실제 인자 평가와 매개변수에 값 전달은 이후 실행 단계의 일이다.
        args = [self.visit(arg) for arg in ctx.argList().expr()] if ctx.argList() else []
        return Call(ctx.IDENT().getText(), args)

    def visitMulDiv(self, ctx):
        return self._binary(ctx)

    def visitAddSub(self, ctx):
        return self._binary(ctx)

    # 사칙연산은 공통으로 연산자와 좌우 피연산자를 보관한다.
    def _binary(self, ctx):
        return BinaryExpr(ctx.getChild(1).getText(), self.visit(ctx.expr(0)),
                          self.visit(ctx.expr(1)))


def build_program(source: str) -> Program:
    """Parse a complete Calc-6 program and return its AST, or raise SyntaxError."""
    from antlr4 import CommonTokenStream, InputStream
    from antlr4.error.ErrorListener import ErrorListener
    from CalcPlusLexer import CalcPlusLexer
    from CalcPlusParser import CalcPlusParser

    # ANTLR의 기본 오류 출력을 예외로 바꿔 호출자에게 전달한다.
    class Errors(ErrorListener):
        def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
            raise SyntaxError(f'{line}:{column}: {msg}')

    # 1. Lexer가 입력 문자를 토큰으로 나눈다.
    lexer = CalcPlusLexer(InputStream(source))
    lexer.removeErrorListeners()
    lexer.addErrorListener(Errors())
    # 2. Parser가 토큰을 문법에 맞춰 Parse Tree로 만든다.
    parser = CalcPlusParser(CommonTokenStream(lexer))
    parser.removeErrorListeners()
    parser.addErrorListener(Errors())
    # 3. Builder가 Parse Tree를 순회해 Program AST를 반환한다.
    return AstBuilder().visit(parser.program())
