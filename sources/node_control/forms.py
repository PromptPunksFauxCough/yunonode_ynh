from django import forms
from .models import NodeConfiguration

class NodeConfigurationForm(forms.ModelForm):
    class Meta:
        model = NodeConfiguration
        exclude = ['id', 'data_dir']
    
    field_order = [
        'network', 'offline',
        'pruned', 'sync_pruned_blocks', 'db_salvage',
        'rpc_bind_ip', 'rpc_bind_port', 'rpc_login', 'confirm_external_bind', 'restricted_rpc',
        'p2p_bind_ip', 'p2p_bind_port', 'p2p_external_port', 'hide_my_port', 'no_igd',
        'out_peers', 'in_peers', 'limit_rate_up', 'limit_rate_down',
        'tx_proxy', 'anonymous_inbound', 'pad_transactions',
        'public_node', 'bootstrap_daemon_address',
        'block_sync_size', 'no_sync',
        'disable_dns_checkpoints', 'enable_dns_blocklist',
        'log_level',
        'start_mining', 'mining_threads', 'bg_mining_enable',
        'no_zmq', 'zmq_rpc_bind_port',
    ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})
