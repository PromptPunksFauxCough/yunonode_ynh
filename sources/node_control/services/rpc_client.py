import requests
import time
from requests.exceptions import ConnectionError, Timeout

class MonerodRPCClient:
    def __init__(self, host='127.0.0.1', port=18081):
        self.url = f"http://{host}:{port}/json_rpc"
        self.timeout = 10

    def _call(self, method, params=None):
        payload = {'jsonrpc': '2.0', 'id': '0', 'method': method, 'params': params or {}}
        try:
            response = requests.post(self.url, json=payload, timeout=self.timeout)
            return response.json().get('result', {})
        except:
            return None

    def get_all_stats(self):
        info = self._call('get_info')
        if not info:
            return {'available': False}

        fee_info = self._call('get_fee_estimate') or {}
        
        start_time = info.get('start_time', 0)
        uptime_str = "---"
        if start_time > 0:
            uptime_seconds = int(time.time()) - start_time
            days, rem = divmod(uptime_seconds, 86400)
            hours, rem = divmod(rem, 3600)
            mins, _ = divmod(rem, 60)
            uptime_str = f"{days}d {hours}h {mins}m"

        h = info.get('height', 0)
        t = info.get('target_height', 0) or h
        
        return {
            'available': True,
            'sync_percentage': round((h / t * 100), 2) if t > 0 else 100,
            'height': h,
            'target_height': t,
            'network': info.get('nettype', 'unknown'),
            'version': info.get('version', 'unknown'),
            'synchronized': info.get('synchronized', False),
            'outgoing_connections': info.get('outgoing_connections_count', 0),
            'incoming_connections': info.get('incoming_connections_count', 0),
            'rpc_connections': info.get('rpc_connections_count', 0),
            'tx_pool_size': info.get('tx_pool_size', 0),
            'difficulty': info.get('difficulty', 0),
            'alt_blocks_count': info.get('alt_blocks_count', 0),
            'database_size': info.get('database_size', 0),
            'white_peerlist_size': info.get('white_peerlist_size', 0),
            'grey_peerlist_size': info.get('grey_peerlist_size', 0),
            'block_weight_limit': info.get('block_weight_limit', 0),
            'block_weight_median': info.get('block_weight_median', 0),
            'update_available': info.get('update_available', False),
            'fee_estimate': fee_info.get('fee', 0),
            'uptime': uptime_str,
        }

def get_rpc_client(host, port):
    return MonerodRPCClient(host=host, port=port)
