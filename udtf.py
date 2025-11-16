from pyspark.sql import SparkSession
from pyspark.sql.functions import udtf, udf
from pyspark.sql.types import IntegerType
import re

#User-Defined Table Function (UDTF)

@udtf(returnType="hashtag: string")
class HashtagExtractor:
    def eval(self, text: str):
        """Extracts hashtags from the input text"""
        if text:
            hashtags = re.findall(r"#\w+", text)
            for hashtag in hashtags:
                yield (hashtag,)

@udf(returnType=IntegerType())
def count_hashtags(self, text: str):
    """Count hashtags from the input text"""
    if text:
        return len(re.findall(r"#\w+", text))
    return 0

