import unittest

from calc6_ast import (Assign, BinaryExpr, Block, Call, CompareExpr, Declare,
                       ExprStmt, Function, IfElse, IntLiteral, Parameter,
                       Program, Return, VarRef, build_program)


class AstBuilderTest(unittest.TestCase):
    def test_functions_parameters_and_returns(self):
        source = '''func int add1(int a1, int b2) { return a1 + b2; }
                    func main() { return; }'''
        self.assertEqual(build_program(source), Program([
            Function('add1', 'int', [Parameter('a1'), Parameter('b2')],
                     Block([Return(BinaryExpr('+', VarRef('a1'), VarRef('b2')))])),
            Function('main', 'void', [], Block([Return(None)])),
        ]))

    def test_calls_are_expressions_and_arguments_preserve_order(self):
        program = build_program('func main() { int x, y; x = read(); write(add(x, 2) * 3); }')
        self.assertEqual(program.functions[0].body, Block([
            Declare('x'), Declare('y'), Assign('x', Call('read', [])),
            ExprStmt(Call('write', [BinaryExpr('*', Call('add', [VarRef('x'), IntLiteral(2)]), IntLiteral(3))])),
        ]))

    def test_nested_blocks_conditions_and_precedence(self):
        program = build_program('func int f(int n) { if (n <= 1) { return 1; } else { { return n * f(n - 1); } } }')
        self.assertEqual(program.functions[0].body, Block([IfElse(
            CompareExpr('<=', VarRef('n'), IntLiteral(1)),
            Block([Return(IntLiteral(1))]),
            Block([Block([Return(BinaryExpr('*', VarRef('n'), Call('f', [BinaryExpr('-', VarRef('n'), IntLiteral(1))])))])]))]))

    def test_children_include_function_parameters_and_body(self):
        func = build_program('func int f(int x) { return x; }').functions[0]
        self.assertEqual(func.children(), (*func.parameters, func.body))
        self.assertEqual(func.body.statements[0].children(), (VarRef('x'),))

    def test_empty_functions_keep_source_order_and_return_types(self):
        self.assertEqual(build_program('func first() {} func int second() {}'), Program([
            Function('first', 'void', [], Block([])),
            Function('second', 'int', [], Block([])),
        ]))

    def test_parameters_keep_names_and_order_for_each_function(self):
        program = build_program('func a(int x1, int y2, int z3) {} func b(int y2) {}')
        self.assertEqual(program.functions[0].parameters,
                         [Parameter('x1'), Parameter('y2'), Parameter('z3')])
        self.assertEqual(program.functions[1].parameters, [Parameter('y2')])

    def test_return_can_contain_a_nested_function_call(self):
        program = build_program('func int f(int x) { return outer(inner(x), read()); }')
        self.assertEqual(program.functions[0].body.statements, [Return(
            Call('outer', [Call('inner', [VarRef('x')]), Call('read', [])]))])

    def test_builtin_calls_use_the_same_expression_node_as_user_calls(self):
        program = build_program('func f() { read(); write(1); custom(); }')
        self.assertEqual(program.functions[0].body.statements, [
            ExprStmt(Call('read', [])), ExprStmt(Call('write', [IntLiteral(1)])),
            ExprStmt(Call('custom', [])),
        ])

    def test_calls_in_condition_and_parenthesized_argument(self):
        program = build_program('func f() { if (read() != check((1 + 2) * 3)) { return; } }')
        self.assertEqual(program.functions[0].body.statements, [IfElse(
            CompareExpr('!=', Call('read', []), Call('check', [
                BinaryExpr('*', BinaryExpr('+', IntLiteral(1), IntLiteral(2)), IntLiteral(3))])),
            Block([Return(None)]), None)])

    def test_argument_expressions_preserve_order_and_associativity(self):
        program = build_program('func f() { send(9 - 4 - 1, 8 / 2 * 3, 7); }')
        self.assertEqual(program.functions[0].body.statements, [ExprStmt(Call('send', [
            BinaryExpr('-', BinaryExpr('-', IntLiteral(9), IntLiteral(4)), IntLiteral(1)),
            BinaryExpr('*', BinaryExpr('/', IntLiteral(8), IntLiteral(2)), IntLiteral(3)),
            IntLiteral(7),
        ]))])

    def test_call_and_return_children_preserve_source_order(self):
        call = Call('f', [IntLiteral(1), Call('g', [VarRef('x')])])
        self.assertEqual(call.children(), tuple(call.arguments))
        self.assertEqual(Return(call).children(), (call,))
        self.assertEqual(Return(None).children(), ())

    def test_builder_does_not_perform_later_semantic_checks(self):
        # 과제 #1은 AST 생성만 담당하므로 이름과 인자 개수를 검사하지 않는다.
        source = 'func read(int x) { missing(1, 2); return; } func read() {}'
        program = build_program(source)
        self.assertEqual([function.name for function in program.functions], ['read', 'read'])
        self.assertEqual(program.functions[0].body.statements[0],
                         ExprStmt(Call('missing', [IntLiteral(1), IntLiteral(2)])))

    def test_invalid_function_signatures_and_calls_are_rejected(self):
        sources = [
            'func f(int) {}', 'func f(int x, y) {}', 'func f(int x,) {}',
            'func f() { call(1,); }', 'func f() { call(,1); }',
            'func f() { return 1, 2; }', 'func f() { return; ',
        ]
        for source in sources:
            with self.subTest(source=source), self.assertRaises(SyntaxError):
                build_program(source)

    def test_invalid_input_is_rejected_including_lexer_errors(self):
        for source in ['', 'func main() { return 1 }', 'func main() { @ return; }', 'func main() {} garbage']:
            with self.subTest(source=source), self.assertRaises(SyntaxError):
                build_program(source)


if __name__ == '__main__':
    unittest.main()
