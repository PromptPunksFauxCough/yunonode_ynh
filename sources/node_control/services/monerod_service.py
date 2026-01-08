import subprocess
import os
import psutil
import time

class MonerodService:
    def __init__(self):
        self.process_name = "monerod"

    def start(self, config):
        if self.status()['running']:
            return {'status': 'error', 'message': 'Daemon is already running.'}

        cmd = [
            self.process_name,
            "--non-interactive",
            "--rpc-bind-ip", config.rpc_bind_ip,
            "--rpc-bind-port", str(config.rpc_bind_port),
            "--p2p-bind-port", str(config.p2p_bind_port),
            "--confirm-external-bind",
            "--log-level", str(config.log_level),
        ]

        if config.network == 'testnet':
            cmd.append("--testnet")
        elif config.network == 'stagenet':
            cmd.append("--stagenet")

        if config.pruned:
            cmd.append("--prune-blockchain")

        if config.data_dir:
            cmd.extend(["--data-dir", config.data_dir])

        try:
            subprocess.Popen(
                cmd,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
                start_new_session=True 
            )
            return {'status': 'success', 'message': 'Monerod started successfully.'}
        except Exception as e:
            return {'status': 'error', 'message': f'Failed to start: {str(e)}'}

    def stop(self):
        stopped = False
        for proc in psutil.process_iter(['name', 'status']):
            if proc.info['name'] == self.process_name and proc.info['status'] != psutil.STATUS_ZOMBIE:
                proc.terminate()
                stopped = True
        
        if stopped:
            return {'status': 'success', 'message': 'Stop signal sent to Monerod.'}
        return {'status': 'error', 'message': 'Monerod is not running or already stopping.'}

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
        time.sleep(1)
        return self.start(config)

monerod_service = MonerodService()
