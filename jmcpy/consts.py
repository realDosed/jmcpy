"""Общие постоянные пакета."""
import re

EMPTY_ITEM = "AAAAAAAAAAA="          # пустой предмет (и пустой значок строки), как его хранит сервер
EMPTY_DESC = '{"translations":{}}'   # пустое описание с переводами
RESULT = "__jmcpy_r_"                # результат функции: локальная переменная __jmcpy_r_<имя>
TEMP = "__jmcpy"                     # временные строчные переменные компилятора
JAVA_NUM = re.compile(r"[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?")  # строка, которую сервер прочтёт как число
# имена файлов, занятые в Windows
DEVICES = {"con", "prn", "aux", "nul"} | {f"{a}{i}" for a in ("com", "lpt") for i in range(10)}
# папки, которые сборка проекта пропускает
SKIP_DIRS = {"__pycache__", "site-packages", "build", "dist", "node_modules", "venv"}
