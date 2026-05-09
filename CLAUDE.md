# Todo 프로젝트

## 프로젝트 개요
할일(Todo) 관리 기능을 Python으로 구현하는 프로젝트.

## 파일 구조
- `todo.py` — 할일 관리 모듈

## 주요 함수 (todo.py)
- `add_task(tasks, task_name)` — tasks 리스트에 새 할일을 추가하고 반환
- `format_task(index, task_name)` — '1. 할일이름' 형태로 포맷해서 문자열 반환
- `main()` — '장보기', '운동하기', '독서하기' 세 항목을 출력

## 실행 방법
```bash
python -X utf8 todo.py
```

## 진행 상황
- [x] add_task, format_task 함수 작성
- [x] main() 함수 및 if __name__ == '__main__' 블록 추가
- [x] git init 및 첫 커밋 완료
