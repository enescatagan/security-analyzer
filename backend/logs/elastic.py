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
