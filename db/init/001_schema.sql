-- Расширения
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";  -- для генерации UUID
CREATE EXTENSION IF NOT EXISTS vector;       -- для pgvector


-- Таблица пользователей
CREATE TABLE IF NOT EXISTS users (
    user_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    phone VARCHAR(20) UNIQUE,
	email varchar(100) UNIQUE,
	password text NOT NULL,
    verified BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP
);

-- Таблица фотографий
CREATE TABLE IF NOT EXISTS photos (
    photo_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,
    s3_url TEXT NOT NULL, -- MinIO ссылка
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Таблица профилей (изменяемые публичные данные)
CREATE TABLE IF NOT EXISTS profiles (
    profile_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID UNIQUE REFERENCES users(user_id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    birth_date DATE,
    gender VARCHAR(20),
    city VARCHAR(100),
    bio TEXT,
    interests JSONB,
    photo_id UUID REFERENCES photos(photo_id) ON DELETE CASCADE,
    created_at TIMESTAMP NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMP
);

-- Таблица взаимодействий (лайки/дизлайки)
CREATE TABLE IF NOT EXISTS interactions (
    interaction_id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(user_id) ON DELETE CASCADE,      -- кто оценивает
    profile_id UUID REFERENCES profiles(profile_id) ON DELETE CASCADE, -- чей профиль оценивают
    action VARCHAR(100),
    comment TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

-- Таблица векторов для pgvector
CREATE TABLE IF NOT EXISTS vectors (
    user_id UUID PRIMARY KEY REFERENCES users(user_id) ON DELETE CASCADE,
    feature_vector vector(512) 
);

-- Индекс для ANN-поиска (ivfflat)
CREATE INDEX IF NOT EXISTS idx_vectors_feature_vector
ON vectors USING ivfflat (feature_vector vector_l2_ops)
WITH (lists = 100);


CREATE INDEX IF NOT EXISTS idx_photos_user_id ON photos(user_id);
CREATE INDEX IF NOT EXISTS idx_profiles_user_id ON profiles(user_id);
CREATE INDEX IF NOT EXISTS idx_interactions_profile_id ON interactions(profile_id);
