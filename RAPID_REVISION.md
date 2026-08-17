# 30-Minute UNIX + SQL Final Revision

## UNIX

```text
grep -i     case-insensitive
grep -v     inverse/not matching
grep -w     whole word
grep -n     line number
^           beginning
$           end

sort        lexical
sort -n     numeric
sort -r     reverse
sort -u     unique

uniq        adjacent duplicates
wc -l       lines
wc -w       words
wc -c       bytes

awk $1      first field
awk $2      second field
awk $0      whole line
awk NR      record number
awk NF      field count

sed 's/a/b/'       substitute
sed '/x/d'         delete matching lines

cut -d ',' -f 2    second comma-separated field

chmod 755          rwx r-x r-x

df                 filesystem space
du                 file/directory usage

>                  overwrite
>>                 append
|                  pipe
```

## SQL

```text
WHERE       row filter
GROUP BY    create groups
HAVING      group filter
ORDER BY    sort
DISTINCT    remove duplicate result rows

COUNT(*)    all rows
COUNT(col)  non-NULL column values

NULL        unknown/missing
IS NULL     correct test

BETWEEN     inclusive range
IN          membership
LIKE %      zero/more chars
LIKE _      one char

INNER JOIN  matching rows
LEFT JOIN   all left + matches
RIGHT JOIN  all right + matches
FULL JOIN   all both sides
CROSS JOIN  Cartesian product

UNION       combine + remove duplicates
UNION ALL   combine + keep duplicates

DELETE      rows
TRUNCATE    empty table
DROP        table object

PRIMARY KEY main row identity
FOREIGN KEY referential relationship

COMMIT      finalize transaction
ROLLBACK    undo uncommitted changes
SAVEPOINT   partial rollback point

ACID        Atomicity, Consistency, Isolation, Durability
```
