from elasticsearch import Elasticsearch

# Elasticsearch connection client
client = Elasticsearch("http://localhost:9200")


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
