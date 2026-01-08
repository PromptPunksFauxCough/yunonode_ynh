from django.db import models

class NodeConfiguration(models.Model):
    NETWORK_CHOICES = [
        ('mainnet', 'Mainnet'),
        ('stagenet', 'Stagenet'),
        ('testnet', 'Testnet'),
    ]

    network = models.CharField(max_length=20, choices=NETWORK_CHOICES, default='mainnet')
    pruned = models.BooleanField(default=True)
    data_dir = models.CharField(max_length=255, blank=True, null=True, help_text="Leave blank for default")
    
    rpc_bind_ip = models.GenericIPAddressField(default='127.0.0.1')
    rpc_bind_port = models.IntegerField(default=18081)
    
    p2p_bind_port = models.IntegerField(default=18080)
    
    log_level = models.IntegerField(default=0)
    max_connections = models.IntegerField(default=50)

    class Meta:
        verbose_name = "Node Configuration"
        verbose_name_plural = "Node Configuration"

    @classmethod
    def get_config(cls):
        config, created = cls.objects.get_or_create(id=1)
        return config

    def __str__(self):
        return f"Monero {self.network.capitalize()} Config"
