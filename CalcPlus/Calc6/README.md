# Calc6: 함수 AST

Calc-6 구현 과제 #1은 함수 정의와 호출을 포함하는 프로그램을 ANTLR Parse Tree에서 AST로 변환한다. 과제 원문은 [subject.md](subject.md), 참조 저장소의 전체 설명은 [README-reference.md](README-reference.md)에 있다.

## 실행과 테스트

Python 3.10 이상이 필요하다. 처음 한 번 프로젝트 가상환경을 만들고 의존성을 설치한다.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

테스트는 가상환경의 Python으로 실행한다.

```bash
.venv/bin/python -m unittest -v
# 또는 .venv/bin/python test_calc6.py
```

`python3 test_calc6.py`에서 `No module named 'antlr4'`가 발생하면 시스템 Python을 사용한 것이다. 위처럼 `.venv/bin/python`을 지정하거나 `source .venv/bin/activate` 후 실행한다.

## 구조

```text
소스 코드 → CalcPlusLexer / CalcPlusParser → Parse Tree
          → AstBuilder → Program → Function → Block → 문장 / 표현식
```

- `CalcPlus.g4`: 과제에 제시된 Calc-6 문법
- `calc6_ast.py`: AST 노드, 변환기, `build_program` 진입점
- `test_calc6.py`: 함수 정의·매개변수·return·호출·제어문·구문 오류 테스트
- `CalcPlusLexer.py`, `CalcPlusParser.py`, `CalcPlusVisitor.py`, `CalcPlusListener.py`, `*.tokens`, `*.interp`: ANTLR 4.13.1 생성 파일

예를 들어 다음 코드는 함수 AST를 만든다.

```python
from calc6_ast import build_program

program = build_program('func int add(int a, int b) { return a + b; }')
print(program.functions[0])
```

`Function`은 이름, 반환형(`int` 또는 `void`), `Parameter` 목록, 본문을 보관한다. `Call`은 함수 이름과 순서가 보존된 인자 표현식 목록을 보관하며 `read`와 `write`도 같은 형태로 표현한다. 값이 없는 `return`은 `Return(None)`이다. `children()`은 AST 자식을 소스 순서로 반환한다. 다중 선언은 변수별 `Declare` 노드로 나뉜다.

문법을 수정했다면 ANTLR 4.13.1의 complete jar로 생성 파일을 다시 만든다.

```bash
java -jar /usr/local/lib/antlr-4.13.1-complete.jar -Dlanguage=Python3 -visitor CalcPlus.g4
```

현재 범위는 AST 생성까지다. 함수 실행, `main` 검사, 내장 함수 연결 및 매개변수 개수 검사는 이후 과제에서 다룬다.

## 구현 과제 #2 스켈레톤

`calc6_executor.py`에 `main` 검색과 실행을 위한 메서드가 준비되어 있다. 아직 구현하지 않은 메서드는 `NotImplementedError`를 발생시킨다. `test_calc6_executor.py`에는 `main` 개수 검사, 실행, 반환을 위한 테스트가 있으며, 과제 #2 구현 시 클래스의 `@unittest.skip`을 제거한다. 테스트의 반환값은 `void main`은 `None`, `int main`은 반환한 정수로 정한 예시다. 변수·대입·블록·조건문과 중첩된 `return` 처리도 구현 중 함께 검증해야 한다.
