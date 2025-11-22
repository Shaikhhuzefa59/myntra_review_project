from src.cloud_io import MongoIO
from src.exception import CustomException
import sys


def fetch_product_names_from_cloud():
    """Return list of product (collection) names stored in MongoDB.

    Collections stored by the scraper use underscores for spaces; this
    function returns readable names with spaces.
    """
    try:
        mongo = MongoIO()
        # access underlying database object to list collection names
        db_obj = getattr(mongo, 'mongo_ins', None)
        if db_obj is None:
            return []

        # some implementations expose _mongo_operation_connect_database
        if hasattr(db_obj, '_mongo_operation_connect_database'):
            coll_names = db_obj._mongo_operation_connect_database.list_collection_names()
        elif hasattr(db_obj, 'list_collection_names'):
            coll_names = db_obj.list_collection_names()
        else:
            # unknown interface
            coll_names = []

        return [name.replace('_', ' ') for name in coll_names]

    except Exception as e:
        raise CustomException(e, sys)