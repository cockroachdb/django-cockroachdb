from django.db.backends.postgresql.introspection import (
    DatabaseIntrospection as PostgresDatabaseIntrospection,
)


class DatabaseIntrospection(PostgresDatabaseIntrospection):
    index_default_access_method = 'prefix'
