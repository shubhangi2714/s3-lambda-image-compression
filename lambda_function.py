cat > lambda_function.py << 'EOF'
import os
import boto3
from io import BytesIO
from PIL import Image
from urllib.parse import unquote_plus

s3 = boto3.client("s3")
DEST_BUCKET = os.environ["DEST_BUCKET"]
MAX_SIZE = (800, 800)

def lambda_handler(event, context):
    for record in event["Records"]:
        src_bucket = record["s3"]["bucket"]["name"]
        key = unquote_plus(record["s3"]["object"]["key"])
        print(f"Processing {key} from {src_bucket}")

        try:
            obj = s3.get_object(Bucket=src_bucket, Key=key)
            image = Image.open(obj["Body"])
            fmt = image.format or "JPEG"

            image.thumbnail(MAX_SIZE)  # keeps aspect ratio

            buffer = BytesIO()
            image.save(buffer, format=fmt, optimize=True, quality=70)
            buffer.seek(0)

            s3.put_object(Bucket=DEST_BUCKET, Key=f"resized-{key}", Body=buffer)
            print(f"Saved resized-{key} to {DEST_BUCKET}")
        except Exception as e:
            print(f"Error processing {key}: {e}")
            raise

    return {"statusCode": 200}
EOF
