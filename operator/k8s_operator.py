from kubernetes import client, config, watch

config.load_kube_config()

v1 = client.BatchV1Api()

def create_job(name):
    job = client.V1Job(
        metadata=client.V1ObjectMeta(name=name),
        spec=client.V1JobSpec(
            template=client.V1PodTemplateSpec(
                spec=client.V1PodSpec(
                    containers=[
                        client.V1Container(
                            name="worker",
                            image="python:3.10",
                            command=["python","-c","print('consumindo fila')"]
                        )
                    ],
                    restart_policy="Never"
                )
            )
        )
    )

    v1.create_namespaced_job("default", job)

watcher = watch.Watch()
for event in watcher.stream(client.CustomObjectsApi().list_cluster_custom_object,
    group="demo.com", version="v1", plural="paymentjobs"):

    name = event['object']['metadata']['name']
    print("novo CRD:", name)
    create_job(name)
