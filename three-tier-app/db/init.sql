CREATE TABLE IF NOT EXISTS tasks (
  id SERIAL PRIMARY KEY,
  title VARCHAR(200) NOT NULL,
  created_at TIMESTAMP DEFAULT NOW()
);
INSERT INTO tasks (title) VALUES ('Set up Jenkins pipeline'), ('Write Selenium tests');
