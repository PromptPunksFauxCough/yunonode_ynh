from django.db import models

class NodeConfiguration(models.Model):
    NETWORK_CHOICES = [
        ('mainnet', 'Mainnet'),
        ('stagenet', 'Stagenet'),
        ('testnet', 'Testnet'),
    ]

    LOG_LEVEL_CHOICES = [(i, str(i)) for i in range(5)]

    network = models.CharField(max_length=20, choices=NETWORK_CHOICES, default='mainnet')
    offline = models.BooleanField(default=False, help_text="Do not connect to peers")

    data_dir = models.CharField(max_length=255, blank=True, null=True)
    pruned = models.BooleanField(default=True, help_text="Prune blockchain")
    sync_pruned_blocks = models.BooleanField(default=False, help_text="Sync from pruned nodes")
    db_salvage = models.BooleanField(default=False, help_text="Salvage corrupted database")

    rpc_bind_ip = models.CharField(max_length=45, default='127.0.0.1')
    rpc_bind_port = models.IntegerField(default=18081)
    rpc_login = models.CharField(max_length=255, blank=True, null=True, help_text="user:pass")
    confirm_external_bind = models.BooleanField(default=False)
    restricted_rpc = models.BooleanField(default=False, help_text="View-only RPC")

    p2p_bind_ip = models.CharField(max_length=45, default='0.0.0.0')
    p2p_bind_port = models.IntegerField(default=18080)
    p2p_external_port = models.IntegerField(default=0, help_text="NAT port, 0=disabled")
    hide_my_port = models.BooleanField(default=False)
    no_igd = models.BooleanField(default=False, help_text="Disable UPnP")

    out_peers = models.IntegerField(default=-1, help_text="-1 for default")
    in_peers = models.IntegerField(default=-1, help_text="-1 for default")
    limit_rate_up = models.IntegerField(default=8192, help_text="kB/s")
    limit_rate_down = models.IntegerField(default=32768, help_text="kB/s")

    tx_proxy = models.CharField(max_length=255, blank=True, null=True, help_text="tor,127.0.0.1:9050")
    anonymous_inbound = models.CharField(max_length=255, blank=True, null=True, help_text="onion,bind:port,maxconn")
    pad_transactions = models.BooleanField(default=False)

    public_node = models.BooleanField(default=False)
    bootstrap_daemon_address = models.CharField(max_length=255, blank=True, null=True, help_text="URL or 'auto'")

    block_sync_size = models.IntegerField(default=0, help_text="0=adaptive")
    no_sync = models.BooleanField(default=False)

    disable_dns_checkpoints = models.BooleanField(default=False)
    enable_dns_blocklist = models.BooleanField(default=False)

    log_level = models.IntegerField(choices=LOG_LEVEL_CHOICES, default=0)

    start_mining = models.CharField(max_length=255, blank=True, null=True, help_text="Wallet address")
    mining_threads = models.IntegerField(default=1)
    bg_mining_enable = models.BooleanField(default=False)

    no_zmq = models.BooleanField(default=False)
    zmq_rpc_bind_port = models.IntegerField(default=18082)

    class Meta:
        verbose_name = "Node Configuration"
        verbose_name_plural = "Node Configuration"

    @classmethod
    def get_config(cls):
        config, created = cls.objects.get_or_create(id=1)
        return config

    def __str__(self):
        return f"Monero {self.network.capitalize()} Config"
