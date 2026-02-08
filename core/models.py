
users = """
        CREATE TABLE users (
            id SERIAL PRIMARY KEY,
            telegram_id BIGINT UNIQUE NOT NULL,
            username VARCHAR(255),
            is_admin BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
products = """
        CREATE TABLE IF NOT EXISTS products (
            id SERIAL PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            price BIGINT NOT NULL,
            description TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

durations = """
        CREATE TABLE IF NOT EXISTS durations (
            id SERIAL PRIMARY KEY,
            from_time TIME NOT NULL,
            to_time TIME NOT NULL,
            seats INT DEFAULT 50,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """

menu_products = """
        CREATE TABLE IF NOT EXISTS menu_products (
            id SERIAL PRIMARY KEY,
            date_of_menu DATE DEFAULT CURRENT_DATE,
            product_id INT REFERENCES products(id) ON DELETE CASCADE,
            amount INT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """
