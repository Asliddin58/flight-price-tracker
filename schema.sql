DROP TABLE IF EXISTS price_checks;
DROP TABLE IF EXISTS routes;

CREATE TABLE routes (
	id SERIAL PRIMARY KEY,
	origin VARCHAR(3) NOT NULL,
	destination VARCHAR(3) NOT NULL,
	departure_date DATE NOT NULL
);

CREATE TABLE price_checks (
	id SERIAL PRIMARY KEY,
	route_id INTEGER NOT NULL REFERENCES Routes(id),
	airline VARCHAR, 
	price NUMERIC(10,2) NOT NULL,
	departure_time TIMESTAMP,
	duration_minutes INTEGER,
	checked_at TIMESTAMP NOT NULL DEFAULT NOW()
);
