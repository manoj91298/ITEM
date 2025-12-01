"""Database connection and session management"""
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.pool import NullPool

# Database URL from environment or use default
DATABASE_URL = os.getenv(
    "DATABASE_URL",
    f"postgresql://{os.getenv('POSTGRES_USER', 'postgres')}:{os.getenv('POSTGRES_PASSWORD', 'password')}@{os.getenv('POSTGRES_HOST', 'localhost')}:{os.getenv('POSTGRES_PORT', 5432)}/{os.getenv('POSTGRES_DB', 'sterna_assets')}"
)

# Create engine with appropriate settings
engine = create_engine(
    DATABASE_URL,
    poolclass=NullPool,
    echo=os.getenv("SQL_ECHO", "false").lower() == "true"
)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Session:
    """Dependency to get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    """Initialize database - create all tables"""
    from models import Base
    
    # Create all tables
    Base.metadata.create_all(bind=engine)
    # Create a default admin user if none exists (development convenience)
    try:
        from models.user import User
        from passlib.context import CryptContext

        pwd_context = CryptContext(schemes=["pbkdf2_sha256", "bcrypt"], deprecated="auto")

        db = SessionLocal()
        try:
            existing = db.query(User).filter(User.username == "admin").first()
            if not existing:
                admin_pass = os.getenv("INITIAL_ADMIN_PASSWORD", "adminpass")
                # bcrypt has a 72-byte limit; truncate to avoid hashing errors
                try:
                    b = admin_pass.encode('utf-8')
                    if len(b) > 72:
                        b = b[:72]
                    admin_pass_trunc = b.decode('utf-8', errors='ignore')
                    hashed = pwd_context.hash(admin_pass_trunc)
                except Exception as exc:
                    # Fallback: if hashing fails, log and skip creating user
                    print("⚠️ Failed to hash admin password:", exc)
                    hashed = None

                if hashed:
                    admin = User(
                        username="admin",
                        email="admin@example.com",
                        password_hash=hashed,
                        first_name="System",
                        last_name="Administrator",
                        role="admin",
                        is_active=True,
                        is_verified=True,
                    )
                    db.add(admin)
                    db.commit()
                    print("✅ Created initial admin user (username: admin)")
        finally:
            db.close()
    except Exception as e:
        print("⚠️ Could not create initial admin user:", e)

    print("✅ Database tables initialized successfully")
