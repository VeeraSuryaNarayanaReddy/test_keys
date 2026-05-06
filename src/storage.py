def get_presigned_url():
    # Test presigned URL
    url = "https://s3.amazonaws.com/my-test-bucket/file.txt?AWSAccessKeyId=AKIAIOSFODNN7EXAMPLE&Signature=vjbyPxybdZaNmBogPtqwI8cgkzM%3D&Expires=1555555555"
    return url

def get_bucket_url():
    return "https://my-unclaimed-bucket-12345.s3.amazonaws.com/"
