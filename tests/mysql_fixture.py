import os
import re
import unittest
from pathlib import Path
from uuid import uuid4
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url

from database import connect_database


def test_engine():
    raw_url = os.environ.get('TEST_DATABASE_URL')
    if not raw_url:
        raise unittest.SkipTest('Set TEST_DATABASE_URL to run MySQL integration tests')
    url = make_url(raw_url)
    if url.get_backend_name() != 'mysql':
        raise ValueError('TEST_DATABASE_URL must use MySQL')
    url = url.set(drivername='mysql+pymysql')
    admin = create_engine(url.set(database=None), isolation_level='AUTOCOMMIT')
    name = 'campus_supply_test_' + uuid4().hex
    engine = None
    try:
        with admin.connect() as conn:
            conn.exec_driver_sql(f'CREATE DATABASE `{name}` CHARACTER SET utf8mb4')
        engine = connect_database(url.set(database=name))
        script = (Path(__file__).resolve().parents[1] / 'sql' / 'mysql.sql').read_text()
        script = re.sub(r'(?m)^--.*$', '', script)
        # This bundled script has no semicolons within its sample string values.
        with engine.begin() as conn:
            for statement in script.split(';'):
                statement = statement.strip()
                if not statement or statement.startswith(('CREATE DATABASE', 'USE ', 'START TRANSACTION', 'COMMIT')):
                    continue
                conn.exec_driver_sql(statement)
        return engine, admin, name
    except BaseException:
        if engine is not None:
            engine.dispose()
        with admin.connect() as conn:
            conn.exec_driver_sql(f'DROP DATABASE IF EXISTS `{name}`')
        admin.dispose()
        raise


def clean_test_engine(fixture):
    engine, admin, name = fixture
    engine.dispose()
    try:
        with admin.connect() as conn:
            conn.exec_driver_sql(f'DROP DATABASE `{name}`')
    finally:
        admin.dispose()
