"""
PDF Chat RAG - Initialization Script

This script helps with initial setup of the application.
"""
import os
import sys
from pathlib import Path

def setup_directories():
    """Create necessary directories."""
    directories = [
        'backend/storage/uploads',
        'logs',
    ]
    
    for directory in directories:
        Path(directory).mkdir(parents=True, exist_ok=True)
        print(f"✓ Created directory: {directory}")


def setup_env_files():
    """Setup environment files from examples."""
    env_files = {
        'backend/.env.example': 'backend/.env',
        'frontend/.env.example': 'frontend/.env',
    }
    
    for src, dst in env_files.items():
        if os.path.exists(src) and not os.path.exists(dst):
            with open(src, 'r') as f:
                content = f.read()
            with open(dst, 'w') as f:
                f.write(content)
            print(f"✓ Created {dst}")
        elif os.path.exists(dst):
            print(f"⚠ {dst} already exists, skipping...")


def main():
    """Run setup."""
    print("=" * 50)
    print("PDF Chat RAG - Initial Setup")
    print("=" * 50)
    
    print("\n1. Creating directories...")
    setup_directories()
    
    print("\n2. Setting up environment files...")
    setup_env_files()
    
    print("\n" + "=" * 50)
    print("Setup completed!")
    print("\nNext steps:")
    print("1. Edit backend/.env with your database credentials")
    print("2. Edit frontend/.env with your API URL")
    print("3. Run: docker-compose -f backend/docker-compose.yml up -d")
    print("4. Run: docker-compose -f frontend/docker-compose.yml up -d")
    print("=" * 50)


if __name__ == '__main__':
    main()
