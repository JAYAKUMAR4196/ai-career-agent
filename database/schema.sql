CREATE TABLE chats(
    id SERIAL PRIMARY KEY,
    user_message TEXT,
    bot_response TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);