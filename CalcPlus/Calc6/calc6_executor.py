"""과제 #2: main을 시작점으로 실행하기 위한 뼈대."""
from calc6_ast import Function, Program


class MainFunctionError(Exception):
    """main 함수가 없거나 둘 이상인 경우의 오류."""


class Executor:
    def find_main(self, program: Program) -> Function:
        """TODO: main 함수가 정확히 하나인지 확인하고 반환한다."""
        raise NotImplementedError('과제 #2: main 함수 검색 및 개수 검증')

    def execute_main(self, function: Function):
        """TODO: 선택한 main의 본문을 실행하고 return 결과를 처리한다."""
        raise NotImplementedError('과제 #2: main 본문 실행')

    def execute(self, program: Program):
        """TODO: main을 찾고 실행 결과를 반환한다."""
        raise NotImplementedError('과제 #2: 프로그램 실행 흐름 연결')


def execute_source(source: str):
    """TODO: 소스를 AST로 변환한 뒤 main부터 실행한다."""
    raise NotImplementedError('과제 #2: AST 생성과 실행 연결')
