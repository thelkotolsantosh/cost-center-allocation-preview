-- Optional SQLite registry for storing allocation inputs.
PRAGMA foreign_keys=ON;
CREATE TABLE pool(id INTEGER PRIMARY KEY, source TEXT NOT NULL, amount_minor INTEGER NOT NULL CHECK(amount_minor>0)) STRICT;
CREATE TABLE destination(pool_id INTEGER NOT NULL REFERENCES pool(id), center TEXT NOT NULL, weight INTEGER NOT NULL CHECK(weight>0), PRIMARY KEY(pool_id,center)) STRICT;
