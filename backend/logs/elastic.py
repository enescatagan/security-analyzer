from django.conf import settings
from elasticsearch import Elasticsearch

# Elasticsearch connection client
client = Elasticsearch(settings.ELASTICSEARCH_URL)


def index_security_log(log_data):
    """
    Index security log data into Elasticsearch.
    """

    response = client.index(
        index="security-logs",
        document=log_data,
    )

    return response


def search_security_logs(query):
    """
    Execute a search query against the
    security-logs index.
    """

    return client.search(
        index="security-logs",
        query=query,
    )
