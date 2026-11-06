-- +goose Up
CREATE TABLE IF NOT EXISTS categories(
    id UUID PRIMARY KEY,
    description VARCHAR(255) NOT NULL UNIQUE,
    created_at TIMESTAMP NOT NULL DEFAULT now(),
    updated_at TIMESTAMP NOT NULL DEFAULT now()
);

-- +goose Down
DROP TABLE IF EXISTS categories;
