import subprocess
import psutil
import time

class MonerodService:
    def __init__(self):
        self.process_name = "monerod"

    def _build_cmd(self, config):
        cmd = [self.process_name, "--non-interactive"]

        if config.network == 'testnet':
            cmd.append("--testnet")
        elif config.network == 'stagenet':
            cmd.append("--stagenet")
        if config.offline:
            cmd.append("--offline")

        if config.data_dir:
            cmd.extend(["--data-dir", config.data_dir])
        if config.pruned:
            cmd.append("--prune-blockchain")
        if config.sync_pruned_blocks:
            cmd.append("--sync-pruned-blocks")
        if config.db_salvage:
            cmd.append("--db-salvage")

        cmd.extend(["--rpc-bind-ip", config.rpc_bind_ip])
        cmd.extend(["--rpc-bind-port", str(config.rpc_bind_port)])
        if config.rpc_login:
            cmd.extend(["--rpc-login", config.rpc_login])
        if config.confirm_external_bind:
            cmd.append("--confirm-external-bind")
        if config.restricted_rpc:
            cmd.append("--restricted-rpc")

        cmd.extend(["--p2p-bind-ip", config.p2p_bind_ip])
        cmd.extend(["--p2p-bind-port", str(config.p2p_bind_port)])
        if config.p2p_external_port > 0:
            cmd.extend(["--p2p-external-port", str(config.p2p_external_port)])
        if config.hide_my_port:
            cmd.append("--hide-my-port")
        if config.no_igd:
            cmd.append("--no-igd")

        if config.out_peers >= 0:
            cmd.extend(["--out-peers", str(config.out_peers)])
        if config.in_peers >= 0:
            cmd.extend(["--in-peers", str(config.in_peers)])
        cmd.extend(["--limit-rate-up", str(config.limit_rate_up)])
        cmd.extend(["--limit-rate-down", str(config.limit_rate_down)])

        if config.tx_proxy:
            cmd.extend(["--tx-proxy", config.tx_proxy])
        if config.anonymous_inbound:
            cmd.extend(["--anonymous-inbound", config.anonymous_inbound])
        if config.pad_transactions:
            cmd.append("--pad-transactions")

        if config.public_node:
            cmd.append("--public-node")
        if config.bootstrap_daemon_address:
            cmd.extend(["--bootstrap-daemon-address", config.bootstrap_daemon_address])

        if config.block_sync_size > 0:
            cmd.extend(["--block-sync-size", str(config.block_sync_size)])
        if config.no_sync:
            cmd.append("--no-sync")

        if config.disable_dns_checkpoints:
            cmd.append("--disable-dns-checkpoints")
        if config.enable_dns_blocklist:
            cmd.append("--enable-dns-blocklist")

        cmd.extend(["--log-level", str(config.log_level)])

        if config.start_mining:
            cmd.extend(["--start-mining", config.start_mining])
            cmd.extend(["--mining-threads", str(config.mining_threads)])
        if config.bg_mining_enable:
            cmd.append("--bg-mining-enable")

        if config.no_zmq:
            cmd.append("--no-zmq")
        else:
            cmd.extend(["--zmq-rpc-bind-port", str(config.zmq_rpc_bind_port)])

        return cmd

    def start(self, config):
        if self.status()['running']:
            return {'status': 'error', 'message': 'Daemon is already running.'}

        cmd = self._build_cmd(config)

        try:
            subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True
            )
            return {'status': 'success', 'message': 'Monerod started.'}
        except Exception as e:
            return {'status': 'error', 'message': f'Failed to start: {str(e)}'}

    def stop(self):
        stopped = False
        for proc in psutil.process_iter(['name', 'status']):
            if proc.info['name'] == self.process_name and proc.info['status'] != psutil.STATUS_ZOMBIE:
                proc.terminate()
                stopped = True

        if stopped:
            return {'status': 'success', 'message': 'Stop signal sent.'}
        return {'status': 'error', 'message': 'Monerod not running.'}

    def status(self):
        for proc in psutil.process_iter(['name', 'status']):
            try:
                if proc.info['name'] == self.process_name:
                    if proc.info['status'] == psutil.STATUS_ZOMBIE:
                        continue
                    return {'running': True, 'pid': proc.pid}
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return {'running': False, 'pid': None}

    def restart(self, config):
        self.stop()
        time.sleep(2)
        return self.start(config)

monerod_service = MonerodService()
