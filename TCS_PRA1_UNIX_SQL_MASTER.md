# TCS PRA-1 / Xplore — UNIX + SQL MCQ Master Source

## Purpose

This is a **single-source preparation document** for the UNIX and SQL/PLSQL MCQ portion associated with TCS Xplore/PRA-style assessments.

It is not a leaked question bank and it does not claim that every future PRA uses exactly this pattern. The analysis is based on:
- reported TCS PRA/Xplore experiences,
- reported previous-question discussions,
- TCS's own description of Xplore,
- official GNU documentation for Unix utilities,
- current SQL documentation for query semantics.

The important goal is to understand the **question patterns**, not memorize a pile of answers.

---

# 1. What the web evidence says

## 1.1 TCS's official position

TCS describes Xplore as a post-offer learning and engagement program containing progressive curriculum, assessments, webinars and other activities. It does not publish a guaranteed public PRA question blueprint on the main Xplore page.

Source:
TCS Xplore official page:
https://www.tcs.com/careers/india/xplore

## 1.2 Strongest PRA-specific evidence found

A 2024 TCS PRA experience posted on LeetCode reports an MCQ section containing SQL and UNIX among other technical subjects. The author reported roughly 30 MCQs in approximately 30–45 minutes and described SQL/UNIX as part of the MCQ section.

Another source reproduces a TCS Xplore curriculum document in which PRA is described as:
- code-based assessment for the programming language,
- MCQs for SQL,
- PLSQL,
- Unix,
- UI.

This is particularly useful because it directly supports your current preparation target.

A 2026 Reddit report from a TCS trainee also describes an assessment containing UNIX/SQL plus programming and technical MCQs, although Reddit reports should be treated as anecdotal rather than official specifications.

### Conclusion

The safest preparation assumption is:

```text
UNIX
SQL
PL/SQL basics
commands + command output
query output
syntax/error identification
scenario-based command/query selection
```

Do NOT assume that only pure SQL syntax is tested. Reported Xplore material explicitly mentions PLSQL as well.

---

# 2. What kind of MCQs should you expect?

Based on the sources, prepare for these categories.

## UNIX

### A. Command identification

Example:

> Which command changes file permissions?

Answer:

```bash
chmod
```

### B. Option identification

Example:

```bash
grep -i
```

What does `-i` do?

Ignore case.

### C. Output prediction

Example:

```bash
echo "apple" | tr 'a-z' 'A-Z'
```

Output:

```text
APPLE
```

### D. Pipeline reasoning

Example:

```bash
cat file.txt | grep "TCS" | sort | uniq
```

You need to understand the data flowing through every stage.

### E. Regular expressions

Especially:

```text
^
$
.
*
[ ]
```

### F. Field processing

Especially:

```bash
awk
cut
```

### G. File processing

Especially:

```bash
sort
uniq
grep
sed
awk
wc
```

### H. Permissions

Especially:

```bash
chmod
rwx
numeric permissions
```

### I. File/system commands

Especially:

```bash
ls
pwd
cd
cp
mv
rm
mkdir
rmdir
find
cat
head
tail
wc
df
du
ps
```

---

# 3. UNIX mental model

The most important idea is:

```text
COMMAND
   ↓
INPUT
   ↓
PROCESSING
   ↓
OUTPUT
```

Unix utilities are designed to work together.

For example:

```bash
cat employees.txt | grep "IT" | sort
```

Conceptually:

```text
employees.txt
      ↓
cat
      ↓
all lines
      ↓
grep "IT"
      ↓
only IT lines
      ↓
sort
      ↓
ordered IT lines
```

The pipe:

```bash
|
```

connects the standard output of one command to the standard input of the next.

This is much more important than memorizing isolated commands.

---

# 4. UNIX COMMAND MASTER

## 4.1 pwd

Print current working directory.

```bash
pwd
```

Mental model:

```text
Where am I?
```

---

## 4.2 ls

List directory contents.

```bash
ls
ls -l
ls -a
ls -la
```

Important:

```text
-l → long format
-a → include hidden entries
```

---

## 4.3 cd

Change directory.

```bash
cd /path
cd ..
cd ~
cd -
```

Mental model:

```text
cd .. → parent directory
cd ~  → home directory
cd -  → previous working directory
```

---

## 4.4 mkdir

Create directories.

```bash
mkdir project
mkdir -p project/src/api
```

`-p` creates missing parent directories as needed.

---

## 4.5 rmdir

Remove empty directories.

```bash
rmdir old_folder
```

It is not the normal command for recursively deleting a directory tree.

---

## 4.6 rm

Remove files.

```bash
rm file.txt
```

Recursive:

```bash
rm -r folder
```

Force:

```bash
rm -f file.txt
```

Recursive + force:

```bash
rm -rf folder
```

This is dangerous because it removes recursively without interactive confirmation in typical usage.

MCQ trap:

```text
rmdir ≠ rm -r
```

---

## 4.7 cp

Copy.

```bash
cp source.txt destination.txt
```

Directory copy commonly:

```bash
cp -r source_dir destination_dir
```

---

## 4.8 mv

Move or rename.

```bash
mv old.txt new.txt
```

It is used both for moving and renaming.

---

## 4.9 cat

Display/concatenate files.

```bash
cat file.txt
```

Concatenate:

```bash
cat file1 file2 > file3
```

This exact style appears in reported old TCS Unix MCQ discussions.

---

# 5. grep

## WHY

`grep` searches input for lines matching a pattern.

Official GNU documentation describes grep as a tool that searches input files for pattern matches and writes matching lines to standard output by default.

## Basic

```bash
grep "java" file.txt
```

Meaning:

```text
search file.txt
for lines containing "java"
```

## Case insensitive

```bash
grep -i "java" file.txt
```

## Invert match

```bash
grep -v "java" file.txt
```

Meaning:

```text
print lines that do NOT match java
```

This is a classic MCQ.

## Whole word

```bash
grep -w "java" file.txt
```

## Count matching lines

```bash
grep -c "java" file.txt
```

## Show line numbers

```bash
grep -n "java" file.txt
```

## Recursive search

```bash
grep -r "java" .
```

## Start of line

```bash
grep '^java' file.txt
```

`^` means beginning of line in the regular-expression context.

## End of line

```bash
grep 'java$' file.txt
```

`$` means end of line.

## Example

Input:

```text
java
javascript
python
java backend
```

Command:

```bash
grep '^java' file.txt
```

matches:

```text
java
javascript
java backend
```

because each starts with `java`.

---

# 6. Regular expressions for MCQs

Memorize the meaning, not the visual shape.

```text
^       start of line
$       end of line
.       one character
*       zero or more repetitions of preceding atom
[abc]   one character from a/b/c
[^abc]  one character not from a/b/c
[0-9]   digit range
```

Example:

```bash
grep '^[0-9]' file.txt
```

Finds lines beginning with a digit.

Example:

```bash
grep 'services$' file.txt
```

Finds lines ending with `services`.

---

# 7. sort

## WHY

`sort` orders lines.

Official GNU documentation describes `sort` as sorting, merging or comparing lines and supports keys and numeric/reverse ordering.

Basic:

```bash
sort file.txt
```

Descending:

```bash
sort -r file.txt
```

Numeric:

```bash
sort -n numbers.txt
```

Numeric descending:

```bash
sort -nr numbers.txt
```

By field:

```bash
sort -k 2 file.txt
```

Field delimiter:

```bash
sort -t ',' -k 2 file.csv
```

Numeric field:

```bash
sort -t ',' -k 2,2n file.csv
```

Unique:

```bash
sort -u file.txt
```

Important distinction:

```bash
sort -u
```

removes duplicates as part of sorting.

---

# 8. uniq

`uniq` removes adjacent duplicate lines.

This is a major MCQ trap.

Input:

```text
A
A
B
A
```

Command:

```bash
uniq
```

Output:

```text
A
B
A
```

The final A remains because it is not adjacent to the previous A.

To remove all duplicates:

```bash
sort file.txt | uniq
```

or commonly:

```bash
sort -u file.txt
```

Official GNU documentation explicitly notes that `uniq` detects repeated lines only when they are adjacent.

---

# 9. wc

Count information.

```bash
wc file.txt
```

Common options:

```text
-l → lines
-w → words
-c → bytes
-m → characters
```

Examples:

```bash
wc -l file.txt
```

means number of lines.

Classic trap:

```text
wc -l → lines
wc -w → words
wc -c → bytes
```

---

# 10. cut

Extract columns/characters.

```bash
cut -d ',' -f 2 file.csv
```

Meaning:

```text
delimiter = comma
field = 2
```

Character range:

```bash
cut -c 1-5 file.txt
```

MCQ mental model:

```text
cut = select pieces
```

---

# 11. awk

This is one of the highest-value Unix tools for PRA-style questions.

`awk` processes input records and fields using pattern/action rules.

GNU documentation describes awk as a data-driven language where patterns select records and actions operate on matching records.

## Fields

For:

```text
101 Milan 50000
```

default whitespace splitting gives:

```text
$1 = 101
$2 = Milan
$3 = 50000
```

Example:

```bash
awk '{print $2}' file.txt
```

prints the second field.

## Sum

```bash
awk '{sum += $3} END {print sum}' file.txt
```

Conceptually:

```text
for each row:
    add field 3

after all rows:
    print sum
```

## Average

```bash
awk '{sum += $2} END {print sum/NR}' file.txt
```

Important special variables:

```text
$0  entire record
$1  first field
$2  second field
NR  current record number
NF  number of fields
```

---

# 12. sed

`sed` is a stream editor.

Typical substitution:

```bash
sed 's/old/new/' file.txt
```

Global replacement on each line:

```bash
sed 's/old/new/g' file.txt
```

Delete matching lines:

```bash
sed '/java/d' file.txt
```

Meaning:

```text
find lines matching java
delete them
```

This style has appeared in reported TCS Unix MCQ material.

---

# 13. chmod and permissions

Unix permissions are commonly represented:

```text
r = read
w = write
x = execute
```

Three classes:

```text
user
group
others
```

Example:

```text
rwxr-xr--
```

Break it:

```text
user   rwx
group  r-x
other  r--
```

Numeric:

```text
r = 4
w = 2
x = 1
```

Therefore:

```text
rwx = 7
r-x = 5
r-- = 4
```

So:

```bash
chmod 754 file
```

means:

```text
user   7 = rwx
group  5 = r-x
other  4 = r--
```

GNU documentation confirms `chmod` changes access permissions/file mode bits.

---

# 14. File/system commands worth knowing

## find

Search files/directories.

```bash
find . -name "*.txt"
```

## head

First lines:

```bash
head file.txt
head -n 5 file.txt
```

## tail

Last lines:

```bash
tail file.txt
tail -n 5 file.txt
```

Follow a growing file:

```bash
tail -f app.log
```

## ps

Process information.

```bash
ps
ps aux
```

## df

Filesystem disk space:

```bash
df -h
```

Think:

```text
df → filesystem free space
```

## du

Directory/file disk usage:

```bash
du -sh folder
```

Think:

```text
du → usage by files/directories
```

Classic MCQ:

```text
df vs du
```

---

# 15. Redirection

## stdout

```bash
command > file.txt
```

Overwrite output file.

## append

```bash
command >> file.txt
```

Append.

## stdin

```bash
command < input.txt
```

Feed file as standard input.

## stderr

```bash
command 2> error.txt
```

Redirect standard error.

## Both

A common shell form:

```bash
command > output.txt 2>&1
```

Meaning:

```text
stdout → output.txt
stderr → same destination
```

---

# 16. Pipelines

Example:

```bash
cat employees.txt | grep "IT" | sort | uniq
```

Read from left to right.

```text
cat
 ↓
all records
 ↓
grep IT
 ↓
only IT records
 ↓
sort
 ↓
ordered records
 ↓
uniq
 ↓
adjacent duplicates removed
```

A question may ask what the final output is.

Do not evaluate the commands independently. Track the data.

---

# 17. HIGH-VALUE UNIX MCQ TRAPS

## Trap 1

```bash
grep -v java file
```

Means lines NOT matching java.

## Trap 2

```bash
grep -i
```

Ignore case.

## Trap 3

```bash
^pattern
```

Beginning.

```bash
pattern$
```

End.

## Trap 4

```bash
uniq
```

Only adjacent duplicates.

## Trap 5

```bash
sort -u
```

Sort + unique.

## Trap 6

```bash
wc -l
```

Lines.

## Trap 7

```bash
awk '{print $2}'
```

Second field.

## Trap 8

```bash
sed '/x/d'
```

Delete matching lines.

## Trap 9

```bash
chmod 755
```

```text
rwx r-x r-x
```

## Trap 10

```bash
df
```

filesystem space.

```bash
du
```

directory/file usage.

---

# 18. SQL — The Correct Mental Model

SQL questions are not primarily about memorizing keywords.

Think in terms of a relational pipeline:

```text
FROM / JOIN
     ↓
WHERE
     ↓
GROUP BY
     ↓
HAVING
     ↓
SELECT
     ↓
DISTINCT
     ↓
ORDER BY
     ↓
LIMIT/FETCH
```

This is a conceptual processing model, not a promise that the database engine physically executes the query in exactly this order.

Official PostgreSQL documentation describes the logical processing stages around FROM, WHERE, GROUP BY/aggregates, HAVING and later result processing. SQLite documentation similarly explains SELECT as a series of conceptual processing stages.

---

# 19. SELECT

Basic:

```sql
SELECT name, salary
FROM employee;
```

All columns:

```sql
SELECT *
FROM employee;
```

Distinct:

```sql
SELECT DISTINCT department
FROM employee;
```

MCQ trap:

```sql
DISTINCT
```

removes duplicate result rows.

It does not mean "select the first unique value of each column independently."

---

# 20. WHERE

Filters individual rows.

```sql
SELECT *
FROM employee
WHERE salary > 50000;
```

Important:

```sql
WHERE salary > 50000
```

is not the same as:

```sql
WHERE salary >= 50000
```

Read the English carefully.

---

# 21. NULL

This is one of the most important SQL MCQ topics.

Wrong:

```sql
WHERE department = NULL
```

Correct:

```sql
WHERE department IS NULL
```

Not null:

```sql
WHERE department IS NOT NULL
```

Why?

`NULL` represents unknown/missing information and does not behave like an ordinary value under `=`.

Three-valued logic matters:

```text
TRUE
FALSE
UNKNOWN
```

---

# 22. AND / OR / NOT

```sql
WHERE salary > 50000
AND department = 'IT'
```

OR:

```sql
WHERE department = 'IT'
OR department = 'HR'
```

NOT:

```sql
WHERE NOT status = 'inactive'
```

Use parentheses when combining complicated conditions:

```sql
WHERE department = 'IT'
AND (salary > 50000 OR experience > 5)
```

---

# 23. BETWEEN

```sql
WHERE salary BETWEEN 30000 AND 50000
```

Important:

`BETWEEN` is inclusive at both ends in standard SQL usage.

Conceptually:

```text
30000 <= salary <= 50000
```

---

# 24. IN

Instead of:

```sql
WHERE department = 'IT'
OR department = 'HR'
OR department = 'Sales'
```

use:

```sql
WHERE department IN ('IT', 'HR', 'Sales')
```

---

# 25. LIKE

Wildcards:

```text
% → zero or more characters
_ → exactly one character
```

Examples:

```sql
WHERE name LIKE 'A%'
```

starts with A.

```sql
WHERE name LIKE '%A'
```

ends with A.

```sql
WHERE name LIKE '%mit%'
```

contains mit.

```sql
WHERE name LIKE '_a%'
```

second character is a.

---

# 26. ORDER BY

```sql
SELECT *
FROM employee
ORDER BY salary;
```

Ascending is the default.

Descending:

```sql
ORDER BY salary DESC;
```

Multiple:

```sql
ORDER BY department ASC, salary DESC;
```

Think:

```text
primary sort → department
tie-breaker → salary
```

---

# 27. Aggregate functions

High priority:

```text
COUNT
SUM
AVG
MIN
MAX
```

Example:

```sql
SELECT AVG(salary)
FROM employee;
```

Count rows:

```sql
SELECT COUNT(*)
FROM employee;
```

Count non-null values in a column:

```sql
SELECT COUNT(department)
FROM employee;
```

These are not always the same.

`COUNT(column)` ignores NULL values.

---

# 28. GROUP BY

## WHY

Without GROUP BY:

```sql
SELECT AVG(salary)
FROM employee;
```

you get one aggregate result for the whole selected dataset.

With:

```sql
SELECT department, AVG(salary)
FROM employee
GROUP BY department;
```

you get one result per department.

Mental model:

```text
all rows
   ↓
partition into departments
   ↓
calculate AVG for each group
```

Official SQL documentation describes GROUP BY as condensing rows sharing grouped values into groups and computing aggregates per group.

---

# 29. HAVING vs WHERE

This is a guaranteed high-value concept.

## WHERE

Filters rows **before grouping**.

```sql
SELECT department, AVG(salary)
FROM employee
WHERE salary > 30000
GROUP BY department;
```

Only rows with salary > 30000 enter the grouping stage.

## HAVING

Filters groups **after grouping**.

```sql
SELECT department, AVG(salary)
FROM employee
GROUP BY department
HAVING AVG(salary) > 50000;
```

This asks:

> Which departments have average salary above 50,000?

Do not write:

```sql
WHERE AVG(salary) > 50000
```

Aggregate functions are not used in WHERE in this ordinary grouped-query pattern because WHERE filters rows before aggregates are formed.

---

# 30. JOINs

Suppose:

```text
employee
---------
id
name
dept_id
```

and:

```text
department
----------
id
name
```

## INNER JOIN

```sql
SELECT e.name, d.name
FROM employee e
INNER JOIN department d
    ON e.dept_id = d.id;
```

Only matching rows.

Mental model:

```text
Employee      Department
   ↓               ↓
        match
          ↓
      output
```

## LEFT JOIN

```sql
SELECT e.name, d.name
FROM employee e
LEFT JOIN department d
    ON e.dept_id = d.id;
```

All rows from the left table remain.

If no department matches, department columns become NULL.

## RIGHT JOIN

All rows from the right side remain.

## FULL OUTER JOIN

All matching and nonmatching rows from both sides.

Support varies by database engine, so understand the relational concept rather than assuming every engine has identical syntax.

---

# 31. JOIN MCQ traps

### INNER JOIN

```text
only matches
```

### LEFT JOIN

```text
all left + matching right
```

### RIGHT JOIN

```text
all right + matching left
```

### FULL OUTER JOIN

```text
everything from both sides
```

### CROSS JOIN

Cartesian product.

If:

```text
A = 3 rows
B = 4 rows
```

then:

```text
A CROSS JOIN B = 12 rows
```

---

# 32. UNION vs UNION ALL

```sql
SELECT name FROM employees
UNION
SELECT name FROM contractors;
```

`UNION` removes duplicate result rows.

```sql
UNION ALL
```

keeps duplicates.

Official PostgreSQL documentation explicitly states that UNION removes duplicates unless ALL is specified.

Important:

The SELECT statements must produce compatible column structures.

---

# 33. Subqueries

A query inside another query.

Example:

```sql
SELECT name
FROM employee
WHERE salary > (
    SELECT AVG(salary)
    FROM employee
);
```

Mental model:

```text
inner query
    ↓
average salary
    ↓
outer query compares each employee
```

---

# 34. IN with subquery

```sql
SELECT name
FROM employee
WHERE dept_id IN (
    SELECT id
    FROM department
    WHERE location = 'Ahmedabad'
);
```

---

# 35. EXISTS

```sql
SELECT d.name
FROM department d
WHERE EXISTS (
    SELECT 1
    FROM employee e
    WHERE e.dept_id = d.id
);
```

Meaning:

> return departments for which at least one matching employee exists.

The actual selected literal `1` is commonly used because the subquery is testing existence, not retrieving a meaningful column.

---

# 36. Correlated subquery

A correlated subquery refers to the outer query.

```sql
SELECT e.name
FROM employee e
WHERE e.salary > (
    SELECT AVG(e2.salary)
    FROM employee e2
    WHERE e2.dept_id = e.dept_id
);
```

Meaning:

> find employees whose salary is greater than the average salary of their own department.

The inner query depends on the current outer row.

---

# 37. DDL / DML / DCL / TCL

## DDL

Structure:

```text
CREATE
ALTER
DROP
TRUNCATE
```

## DML

Data manipulation:

```text
INSERT
UPDATE
DELETE
```

Some curricula classify SELECT separately as DQL.

## DCL

Permissions:

```text
GRANT
REVOKE
```

## TCL

Transactions:

```text
COMMIT
ROLLBACK
SAVEPOINT
```

MCQ questions often ask classification.

---

# 38. DELETE vs TRUNCATE vs DROP

## DELETE

```sql
DELETE FROM employee
WHERE id = 10;
```

Removes selected rows.

Can use WHERE.

## TRUNCATE

```sql
TRUNCATE TABLE employee;
```

Removes all rows from the table while keeping the table object itself.

Its transaction/rollback behavior can depend on the database system. Do not blindly memorize "TRUNCATE cannot be rolled back" as a universal SQL law.

## DROP

```sql
DROP TABLE employee;
```

Removes the table object itself.

Mental model:

```text
DELETE   → remove rows
TRUNCATE → empty table
DROP     → remove table
```

---

# 39. Primary key

A primary key identifies a row.

Properties:

```text
unique
not null
```

A table has one primary-key constraint, although the key can contain multiple columns.

Composite:

```text
PRIMARY KEY (student_id, course_id)
```

---

# 40. Foreign key

Represents a relationship to a key in another table.

Example:

```sql
CREATE TABLE employee (
    id INT PRIMARY KEY,
    dept_id INT,
    FOREIGN KEY (dept_id)
        REFERENCES department(id)
);
```

Purpose:

```text
referential integrity
```

---

# 41. UNIQUE vs PRIMARY KEY

Both enforce uniqueness, but conceptually:

```text
PRIMARY KEY → row's main identifier
UNIQUE       → alternate uniqueness constraint
```

Primary key columns cannot contain NULL.

NULL behavior of UNIQUE constraints can vary by database engine, so MCQs that ask exact NULL behavior should be interpreted according to the named database.

---

# 42. Normalization

High-level goals:

```text
reduce redundancy
avoid update anomalies
improve data integrity
```

Important forms:

## 1NF

Atomic values; no repeating groups in the relational sense.

## 2NF

1NF + no partial dependency on part of a composite key.

## 3NF

2NF + no problematic transitive dependency of non-key attributes on the key.

MCQs often give a table and ask which normal form is violated.

---

# 43. Transactions

A transaction groups operations into a logical unit.

ACID:

```text
A → Atomicity
C → Consistency
I → Isolation
D → Durability
```

## COMMIT

Makes the transaction's changes durable according to the database's transaction semantics.

## ROLLBACK

Undo uncommitted transaction changes.

## SAVEPOINT

Create a point inside a transaction to which you can partially roll back.

---

# 44. SQL NULL and three-valued logic

This deserves repetition because MCQs love it.

```sql
NULL = NULL
```

does not evaluate to ordinary TRUE.

Use:

```sql
IS NULL
```

and:

```sql
IS NOT NULL
```

Logical states can be:

```text
TRUE
FALSE
UNKNOWN
```

This can affect:

```sql
WHERE
AND
OR
NOT
```

---

# 45. SQL query output analysis

Given:

```text
employee
id | name | dept | salary
1  | A    | IT   | 50000
2  | B    | IT   | 60000
3  | C    | HR   | 40000
4  | D    | HR   | 50000
```

Query:

```sql
SELECT dept, AVG(salary)
FROM employee
GROUP BY dept;
```

Mental calculation:

```text
IT → (50000 + 60000) / 2 = 55000
HR → (40000 + 50000) / 2 = 45000
```

Output has two groups.

Now:

```sql
SELECT dept, AVG(salary)
FROM employee
GROUP BY dept
HAVING AVG(salary) > 50000;
```

Only:

```text
IT
```

survives.

---

# 46. SQL MCQ priority ranking

## 🔴 Tier 1 — Must master

```text
SELECT
WHERE
DISTINCT
ORDER BY
GROUP BY
HAVING
COUNT/SUM/AVG/MIN/MAX
INNER JOIN
LEFT JOIN
NULL
IN
BETWEEN
LIKE
UNION / UNION ALL
subqueries
DELETE / TRUNCATE / DROP
primary key / foreign key
```

## 🟠 Tier 2 — Strongly recommended

```text
EXISTS
correlated subquery
self join
CASE
COALESCE
constraints
normalization
transactions
ACID
COMMIT
ROLLBACK
SAVEPOINT
indexes
views
```

## 🟡 Tier 3 — If your Xplore material includes them

```text
PL/SQL
procedures
functions
cursors
triggers
exception handling
packages
```

The reported TCS Xplore curriculum specifically mentions PLSQL alongside SQL and Unix, so skipping it completely is an unnecessary gamble.

---

# 47. PL/SQL essentials

PL/SQL is Oracle's procedural extension around SQL.

Basic structure:

```sql
DECLARE
    v_salary NUMBER;
BEGIN
    SELECT salary
    INTO v_salary
    FROM employee
    WHERE id = 1;

    DBMS_OUTPUT.PUT_LINE(v_salary);
EXCEPTION
    WHEN NO_DATA_FOUND THEN
        DBMS_OUTPUT.PUT_LINE('No employee');
END;
/
```

Know the conceptual sections:

```text
DECLARE
BEGIN
EXCEPTION
END;
```

## Variables

```sql
v_salary NUMBER;
v_name VARCHAR2(100);
```

## IF

```sql
IF v_salary > 50000 THEN
    ...
ELSIF v_salary > 30000 THEN
    ...
ELSE
    ...
END IF;
```

## LOOP

```sql
LOOP
    ...
    EXIT WHEN condition;
END LOOP;
```

## Cursor concept

A cursor represents a mechanism for processing query results, especially when procedural row-by-row handling is required.

Know the difference between:
- implicit cursor behavior
- explicit cursors

## Exceptions

Common named exceptions:

```text
NO_DATA_FOUND
TOO_MANY_ROWS
ZERO_DIVIDE
```

---

# 48. UNIX + SQL mixed thinking

Some MCQs test whether you can reason about data processing rather than recall a command.

UNIX:

```bash
cat file | grep "IT" | awk '{sum += $3} END {print sum}'
```

SQL:

```sql
SELECT SUM(salary)
FROM employee
WHERE department = 'IT';
```

Both are conceptually:

```text
filter
 ↓
aggregate
 ↓
output
```

The syntax differs, but the reasoning is the same.

This is why understanding data flow is more useful than memorizing 200 commands.

---

# 49. High-probability MCQ question forms

## UNIX

Expect questions like:

1. Which command changes permissions?
2. What does `grep -v` do?
3. What does `grep -i` do?
4. What does `^` mean in grep regex?
5. What does `$` mean?
6. Which command removes adjacent duplicates?
7. Why use `sort | uniq`?
8. What does `wc -l` return?
9. What does `$2` mean in awk?
10. What does `NR` mean?
11. What does `NF` mean?
12. Which sed command deletes matching lines?
13. Which command finds files?
14. Which command shows disk filesystem usage?
15. Difference between df and du?
16. What does chmod 755 mean?
17. What does `>` do?
18. Difference between `>` and `>>`?
19. What does `|` do?
20. What output does a pipeline produce?

## SQL

Expect questions like:

1. Difference between WHERE and HAVING?
2. What does GROUP BY do?
3. COUNT(*) vs COUNT(column)?
4. What happens with NULL?
5. Difference between INNER and LEFT JOIN?
6. What does UNION remove?
7. Difference between UNION and UNION ALL?
8. What does DISTINCT do?
9. What does BETWEEN include?
10. What does `%` mean in LIKE?
11. What does `_` mean?
12. What does a subquery return?
13. What is a correlated subquery?
14. Difference between DELETE/TRUNCATE/DROP?
15. What is a primary key?
16. What is a foreign key?
17. What is normalization?
18. What are ACID properties?
19. COMMIT vs ROLLBACK?
20. What does EXISTS test?
21. What does a LEFT JOIN return when no match exists?
22. What does GROUP BY + HAVING produce?
23. What happens when aggregate functions are used without GROUP BY?
24. What is a self join?
25. What is a view?
26. What is an index?
27. What is a trigger?
28. Basic PL/SQL block structure?
29. Common PL/SQL exceptions?
30. Procedure vs function?

---

# 50. Output-question strategy

## UNIX

Never guess the final command output immediately.

Break the pipeline:

```text
command 1 output
      ↓
command 2 output
      ↓
command 3 output
      ↓
final output
```

Example:

```bash
printf "B\nA\nB\n" | sort | uniq
```

Step 1:

```text
B
A
B
```

After sort:

```text
A
B
B
```

After uniq:

```text
A
B
```

## SQL

Build intermediate tables mentally.

For:

```sql
SELECT department, COUNT(*)
FROM employee
WHERE salary > 30000
GROUP BY department
HAVING COUNT(*) >= 2
ORDER BY department;
```

Think:

```text
employee rows
 ↓
salary filter
 ↓
remaining rows
 ↓
group by department
 ↓
count each group
 ↓
keep groups count >= 2
 ↓
sort department
```

---

# 51. One-page UNIX memory map

```text
NAVIGATION
pwd
cd
ls

FILES
cat
cp
mv
rm
mkdir
rmdir
touch

SEARCH
find
grep

TEXT
sort
uniq
cut
awk
sed
tr

COUNT
wc

VIEW
head
tail

PROCESS
ps

STORAGE
df
du

PERMISSIONS
chmod

PIPELINE
|

REDIRECTION
>
>>
<
2>
```

---

# 52. One-page SQL memory map

```text
READ
SELECT

FILTER ROWS
WHERE

GROUP
GROUP BY

FILTER GROUPS
HAVING

SORT
ORDER BY

REMOVE DUPLICATE RESULT ROWS
DISTINCT

AGGREGATE
COUNT
SUM
AVG
MIN
MAX

COMBINE TABLES
JOIN

COMBINE RESULT SETS
UNION
UNION ALL

NESTED LOGIC
SUBQUERY
EXISTS

STRUCTURE
CREATE
ALTER
DROP
TRUNCATE

DATA
INSERT
UPDATE
DELETE

PERMISSIONS
GRANT
REVOKE

TRANSACTION
COMMIT
ROLLBACK
SAVEPOINT
```

---

# 53. Final preparation strategy

Do not spend your preparation time equally across every command.

Use this order.

## Day 1 — UNIX fundamentals

Master:

```text
ls
cd
pwd
cp
mv
rm
mkdir
cat
head
tail
wc
find
```

Then immediately practice output questions.

## Day 2 — UNIX text processing

Master:

```text
grep
regex
sort
uniq
cut
awk
sed
tr
```

This is the high-value section.

## Day 3 — UNIX pipelines

Practice:

```text
grep | sort
sort | uniq
awk
grep | awk
cat | grep | sort | uniq
```

## Day 4 — SQL fundamentals

Master:

```text
SELECT
WHERE
DISTINCT
ORDER BY
LIKE
IN
BETWEEN
NULL
```

## Day 5 — SQL aggregation

Master:

```text
COUNT
SUM
AVG
MIN
MAX
GROUP BY
HAVING
```

## Day 6 — SQL relationships

Master:

```text
INNER JOIN
LEFT JOIN
RIGHT JOIN
FULL JOIN
CROSS JOIN
SELF JOIN
UNION
UNION ALL
```

## Day 7 — SQL advanced MCQ concepts

Master:

```text
subqueries
EXISTS
correlated queries
keys
constraints
normalization
transactions
ACID
views
indexes
DELETE/TRUNCATE/DROP
```

Then review PL/SQL basics.

---

# 54. Final "must know cold" list

If time becomes limited, memorize the concepts in this exact order.

## UNIX

```text
grep -i
grep -v
grep -w
grep -n
^
$
sort
sort -n
sort -r
sort -u
uniq
wc -l
wc -w
wc -c
awk $1 $2 $3
awk NR
awk NF
sed s/// 
sed /pattern/d
cut -d -f
chmod
rwx
755
find
df
du
>
>>
|
```

## SQL

```text
WHERE
GROUP BY
HAVING
COUNT(*)
COUNT(column)
NULL
IS NULL
LIKE
%
_
BETWEEN
IN
ORDER BY
DISTINCT
INNER JOIN
LEFT JOIN
RIGHT JOIN
FULL JOIN
CROSS JOIN
UNION
UNION ALL
subquery
EXISTS
DELETE
TRUNCATE
DROP
PRIMARY KEY
FOREIGN KEY
NORMALIZATION
ACID
COMMIT
ROLLBACK
SAVEPOINT
VIEW
INDEX
TRIGGER
PL/SQL block
```

---

# 55. Security / engineering considerations

Even though this is an MCQ preparation source, learn the real-world meaning.

## UNIX

Be careful with:

```bash
rm -rf
```

Do not run destructive commands on paths you have not verified.

Avoid unsafe shell construction from untrusted input.

Understand permissions instead of making everything:

```bash
chmod 777
```

## SQL

Never construct application SQL by concatenating untrusted input.

Bad:

```python
query = "SELECT * FROM users WHERE name = '" + name + "'"
```

Use parameterized queries.

Understand that SQL injection is a query-construction problem, not something solved by hiding the database.

---

# 56. Common mistakes to avoid

### UNIX

- thinking `uniq` removes every duplicate regardless of adjacency
- confusing `df` and `du`
- confusing `grep -v` with `grep -i`
- forgetting `^` means beginning and `$` means end
- treating `$2` in awk as a shell variable
- confusing `>` with `>>`
- confusing `rm -r` and `rmdir`
- forgetting that `sort` defaults to lexical/text ordering unless numeric options are used

### SQL

- using `= NULL`
- putting aggregate conditions in WHERE
- confusing WHERE and HAVING
- confusing UNION and UNION ALL
- forgetting LEFT JOIN preserves unmatched left rows
- confusing COUNT(*) and COUNT(column)
- assuming DELETE/TRUNCATE/DROP are interchangeable
- assuming all database engines have identical transaction/NULL/DDL behavior
- forgetting that SQL NULL participates in three-valued logic

---

# 57. Source quality and how to use this document

### Official / primary references

Use these for semantic truth:

- TCS Xplore official page
- GNU grep manual
- GNU Coreutils manual
- GNU awk manual
- PostgreSQL SQL documentation
- SQLite SQL documentation

### Experience reports

Use these to infer **what candidates reported seeing**, not as guarantees:

- LeetCode TCS PRA experience
- Reddit TCS trainee reports
- historical TCS Xplore MCQ collections
- third-party TCS curriculum reproductions

The distinction matters.

A candidate report can tell us:

> "People reported seeing grep and SQL aggregation questions."

It cannot prove:

> "Your exact 2026 PRA will contain exactly 30 questions and exactly these commands."

Prepare for the concept family, not a leaked-pattern fantasy.
