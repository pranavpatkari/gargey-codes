"""Checks the Oracle SQL path and every exam question.
SQL: every statement is parsed as Oracle SQL (sqlglot). Portable statements are also run on
PostgreSQL (with small Oracle-compatible helper functions) against the lesson schema, and the
results are printed for review. Oracle-only statements are listed as "parse-only".
Quiz: every question with code is run (python / node / java) and the marked answer must equal the output.
Needs: pip install sqlglot · PostgreSQL reachable via PGHOST/PGPORT (psql) · node · JDK 17+."""
import json, os, re, subprocess, sys, tempfile
import logging, sqlglot
logging.getLogger('sqlglot').setLevel(logging.ERROR)

HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(os.path.join(HERE, 'content.json')))
fails = 0
def fail(*a):
    global fails; fails += 1; print('FAIL', *a)

SCHEMA = """
SET client_min_messages = warning; DROP SCHEMA IF EXISTS hr CASCADE; CREATE SCHEMA hr; SET search_path = hr;
CREATE TABLE dual (dummy varchar(1)); INSERT INTO dual VALUES ('X');
CREATE TABLE departments (department_id numeric(4) PRIMARY KEY, department_name varchar(30) NOT NULL, location varchar(20));
INSERT INTO departments VALUES (10,'Admin','Pune'),(20,'Sales','Mumbai'),(30,'IT','Pune'),(40,'Support','Delhi');
CREATE TABLE employees (employee_id numeric(6) PRIMARY KEY, first_name varchar(20), last_name varchar(25) NOT NULL, email varchar(25) NOT NULL,
  salary numeric(8,2), commission_pct numeric(2,2), hire_date date NOT NULL, job_id varchar(10) NOT NULL, manager_id numeric(6), department_id numeric(4) REFERENCES departments);
INSERT INTO employees VALUES
 (100,'Gargey','Boss','GBOSS',24000,NULL,'2015-06-17','PRESIDENT',NULL,10),
 (101,'Izumi','Patkari','IZUMI',17000,NULL,'2018-01-13','IT_MGR',100,30),
 (102,'Raju','Kale','RAJU',9000,0.20,'2019-03-05','SA_REP',100,20),
 (103,'Farhan','Shaikh','FARHAN',6000,0.10,'2020-07-21','SA_REP',102,20),
 (104,'Priya','Pawar','PRIYA',9000,NULL,'2021-02-11','IT_PROG',101,30),
 (105,'Chetan','Rao','CHETAN',4800,NULL,'2022-09-30','IT_PROG',101,30),
 (106,'Pia','Desai','PIA',3100,NULL,'2023-12-01','CLERK',100,NULL);
CREATE TABLE job_grades (grade char(1), lowest_sal numeric, highest_sal numeric);
INSERT INTO job_grades VALUES ('A',1000,4999),('B',5000,9999),('C',10000,19999),('D',20000,30000);
CREATE FUNCTION nvl2(a anyelement, b anycompatible, c anycompatible) RETURNS anycompatible AS $$ SELECT CASE WHEN a IS NOT NULL THEN b ELSE c END $$ LANGUAGE sql;
CREATE FUNCTION instr(s text, f text) RETURNS int AS $$ SELECT strpos(s, f) $$ LANGUAGE sql;
CREATE FUNCTION lpad(n numeric, l int, f text) RETURNS text AS $$ SELECT lpad(n::text, l, f) $$ LANGUAGE sql;
CREATE FUNCTION add_months(d date, n int) RETURNS date AS $$ SELECT CASE WHEN d = (date_trunc('month', d) + interval '1 month - 1 day')::date
  THEN (date_trunc('month', d + make_interval(months => n)) + interval '1 month - 1 day')::date ELSE (d + make_interval(months => n))::date END $$ LANGUAGE sql;
CREATE FUNCTION months_between(a date, b date) RETURNS numeric AS $$ SELECT (extract(year FROM a) - extract(year FROM b)) * 12 + extract(month FROM a) - extract(month FROM b) + (extract(day FROM a) - extract(day FROM b)) / 31.0 $$ LANGUAGE sql;
CREATE FUNCTION last_day(d date) RETURNS date AS $$ SELECT (date_trunc('month', d) + interval '1 month - 1 day')::date $$ LANGUAGE sql;
CREATE FUNCTION next_day(d date, day text) RETURNS date AS $$ SELECT d + ((array_position(ARRAY['SUNDAY','MONDAY','TUESDAY','WEDNESDAY','THURSDAY','FRIDAY','SATURDAY'], upper(day)) - 1 - extract(dow FROM d)::int + 7 - 1) % 7 + 1) $$ LANGUAGE sql;
CREATE FUNCTION trunc(d date, f text) RETURNS date AS $$ SELECT date_trunc(lower(f), d)::date $$ LANGUAGE sql;
CREATE FUNCTION round(d date, f text) RETURNS date AS $$ SELECT CASE WHEN upper(f) = 'YEAR' THEN CASE WHEN extract(month FROM d) >= 7 THEN (date_trunc('year', d) + interval '1 year')::date ELSE date_trunc('year', d)::date END ELSE NULL END $$ LANGUAGE sql;
CREATE FUNCTION systimestamp() RETURNS timestamptz AS $$ SELECT now() $$ LANGUAGE sql;
CREATE TABLE high_paid (id numeric, sal numeric); CREATE TABLE sales_pay (id numeric, sal numeric); CREATE TABLE others (id numeric, sal numeric);
"""

PARSE_ONLY = ['DESCRIBE', '&dept_id', 'MAX(AVG', '(+)', 'SET UNUSED', 'FLASHBACK', 'INVISIBLE', 'SYNONYM', 'MODIFY (', 'ADD (', "q'[", 'INSERT ALL', 'INSERT FIRST', 'SESSIONTIMEZONE', 'ALTER SESSION', 'FROM_TZ', 'TO_YMINTERVAL']

def split_sql(code):
    out, cur = [], []
    for line in code.split('\n'):
        cur.append(line)
        if line.rstrip().endswith(';') or line.strip().upper().startswith('DESCRIBE'):
            out.append('\n'.join(cur).strip().rstrip(';')); cur = []
    if ''.join(cur).strip(): out.append('\n'.join(cur).strip().rstrip(';'))
    return out

ORACLE_ONLY_SYNTAX = ('DESCRIBE', 'FLASHBACK TABLE')  # valid Oracle that sqlglot cannot parse
def parse_ok(stmt):
    if stmt.upper().startswith(ORACLE_ONLY_SYNTAX): return True
    try:
        sqlglot.parse_one(stmt.replace('&dept_id', '30').replace("q'[Gargey's team]'", "'Gargey''s team'"), read='oracle'); return True
    except Exception as e:
        return str(e).split('\n')[0][:160]

def to_pg(stmt):
    m = re.match(r'RENAME (\w+) TO (\w+)$', stmt)
    if m: return f'ALTER TABLE {m[1]} RENAME TO {m[2]}'
    s = re.sub(r"(\w+)\.NEXTVAL", r"nextval('\1')", stmt)
    s = re.sub(r"(\w+)\.CURRVAL", r"currval('\1')", s)
    s = sqlglot.transpile(s, read='oracle', write='postgres')[0]
    s = s.replace('CURRENT_TIMESTAMP', 'CURRENT_DATE').replace(' NOCACHE', '')
    s = re.sub(r'\bVARCHAR2\b', 'VARCHAR', s).replace('DECIMAL GENERATED', 'BIGINT GENERATED')
    return s

def psql(sql):
    r = subprocess.run(['psql', '-X', '-q', '-v', 'ON_ERROR_STOP=0', '-P', 'pager=off', '-U', os.environ.get('PGUSER', 'postgres')], input=sql, capture_output=True, text=True)
    return r.stdout + r.stderr

def main():
    global fails
    # ---------- SQL ----------
    for u in C['units']:
        if u['run'] not in ('ora', 'ora-parse'): continue
        stmts = split_sql(u['code'])
        for st in stmts:
            ok = parse_ok(st)
            if ok is not True: fail(u['id'], 'parse', ok, '::', st[:70])
        for i, d in enumerate(u['drills']):
            for st in split_sql(d['code']):
                ok = parse_ok(st)
                if ok is not True: fail(u['id'], 'drill', i, 'parse', ok)
        if u['run'] == 'ora-parse':
            print(f'== {u["id"]}: {len(stmts)} statements parsed (Oracle-only unit)'); continue
        script = [SCHEMA, 'BEGIN;']
        skipped = []
        for st in stmts:
            if any(k in st for k in PARSE_ONLY): skipped.append(st.split('\n')[0][:50]); continue
            script.append(f"\\echo '>>> {st.splitlines()[0][:60].replace(chr(39), chr(96))}'")
            script.append(to_pg(st) + ';')
        script.append('ROLLBACK;')
        out = psql('\n'.join(script))
        print(f'== {u["id"]} (parse-only: {skipped})')
        print(out.strip())
        if 'ERROR' in out: fail(u['id'], 'postgres run has errors')

    # ---------- Quiz ----------
    def run_code(lang, code):
        d = tempfile.mkdtemp()
        if lang == 'py':
            p = os.path.join(d, 'q.py'); open(p, 'w').write(code); cmd = [sys.executable, p]
        elif lang == 'js':
            cmd = ['node', '-e', code]
        elif lang == 'node':
            p = os.path.join(d, 'q.js'); open(p, 'w').write(code); cmd = ['node', p]
        elif lang == 'java':
            open(os.path.join(d, 'Main.java'), 'w').write(code); cmd = ['java', 'Main.java']
        r = subprocess.run(cmd, cwd=d, capture_output=True, text=True, timeout=60)
        return r.returncode, r.stdout.strip(), r.stderr

    ERRWORDS = ('Error', 'Exception', 'error')
    nq = nrun = 0
    for u in C['units']:
        for k, q in enumerate(u.get('quiz', [])):
            nq += 1
            if not q['lang']: continue
            nrun += 1
            code, out, err = run_code(q['lang'], q['code'])
            want = q['opts'][q['a']]
            if code == 0:
                if out != want: fail(u['id'], 'quiz', k, 'got', repr(out), 'marked', repr(want))
            else:
                name = re.findall(r'(\w+(?:Error|Exception))', err)
                if not any(want.startswith(n) or n in want for n in name):
                    fail(u['id'], 'quiz', k, 'crashed', name[:2], 'marked', repr(want))
    print(f'quiz: {nq} questions, {nrun} run and checked')
    print('fails', fails)


if __name__ == "__main__":
    main()
