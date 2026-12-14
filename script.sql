CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL
);

INSERT INTO usuarios (username, password_hash) VALUES
    ('admin', 'PEGA_AQUI_EL_HASH_DE_admin123'),
    ('chavez', 'PEGA_AQUI_EL_HASH_DE_chavez123');