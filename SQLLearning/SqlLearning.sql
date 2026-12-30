sqlite> .tables
sqlite> .open Shop.db
sqlite> .tables
Friends
sqlite> CREATE TABLE Persons (
  PersonID INTEGER,
  LastName TEXT,
  FirstName TEXT,
  Address TEXT,
  City TEXT,
);
Error: in prepare, near ")": syntax error (1)
sqlite> CREATE TABLE Persons (
  PersonID INTEGER,
  LastName TEXT,
  FirstName TEXT,
  Address TEXT,
  City TEXT,
);
Error: in prepare, near ")": syntax error (1)
sqlite> CREATE TABLE Persons (
  PersonID INTEGER,
  LastName TEXT,
  FirstName TEXT,
  Address TEXT,
  City TEXT,
);
Error: in prepare, near ")": syntax error (1)
sqlite> CREATE TABLE Persons (
  PersonID INTEGER,
  LastName TEXT,
  FirstName TEXT,
  Address TEXT,
  City TEXT,Age INTEGER
);
sqlite> .show
        echo: off
         eqp: off
     explain: auto
     headers: off
        mode: list
   nullvalue: ""
      output: stdout
colseparator: "|"
rowseparator: "\n"
       stats: off
       width: 
    filename: Shop.db
sqlite> 
sqlite> .tables
Friends  Persons
sqlite> 
sqlite> SELECT * Friends;
Error: in prepare, near "Friends": syntax error (1)
sqlite> SELECT * From Friends;
Emil|30
Johana|600
sqlite> SELECT sql FROM sqlite_master
WHERE name = 'Persons';
CREATE TABLE Persons (
  PersonID INTEGER,
  LastName TEXT,
  FirstName TEXT,
  Address TEXT,
  City TEXT,Age INTEGER
)
sqlite> SELECT sql FROM sqlite_master
WHERE name = 'Friends';
CREATE TABLE Friends (Name TEXT, Age INTEGER)
sqlite> INSERT INTO Persons (PersonID, LastName, FirstName, Address, City, Age) VALUES(897, 'Clock', 'Alarm', 'CoolAve', 'Plainsboro', 96);
sqlite> SELECT * From Persons;
897|Clock|Alarm|CoolAve|Plainsboro|96
sqlite> Count(*) From Persons;
Error: in prepare, near "Count": syntax error (1)
sqlite> SELECT COUNT(*) From Persons
