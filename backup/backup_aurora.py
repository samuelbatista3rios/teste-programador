import boto3
from datetime import datetime, timedelta

rds = boto3.client('rds')
s3 = boto3.client('s3')

CLUSTER = 'meu-cluster'
BUCKET = 'meu-bucket'

snap = f"{CLUSTER}-{datetime.now().strftime('%Y%m%d')}"

rds.create_db_cluster_snapshot(
    DBClusterSnapshotIdentifier=snap,
    DBClusterIdentifier=CLUSTER
)

snaps = rds.describe_db_cluster_snapshots()['DBClusterSnapshots']

for s in snaps:
    date = s['SnapshotCreateTime'].replace(tzinfo=None)
    if date < datetime.now() - timedelta(days=30):
        rds.delete_db_cluster_snapshot(
            DBClusterSnapshotIdentifier=s['DBClusterSnapshotIdentifier']
        )
