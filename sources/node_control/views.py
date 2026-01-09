from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_POST

from .models import NodeConfiguration
from .forms import NodeConfigurationForm
from .services.monerod_service import monerod_service
from .services.rpc_client import get_rpc_client

def dashboard(request):
    config = NodeConfiguration.get_config()
    service_status = monerod_service.status()
    stats = {'available': False}
    
    if service_status['running']:
        try:
            rpc = get_rpc_client(host=config.rpc_bind_ip, port=config.rpc_bind_port)
            stats = rpc.get_all_stats()
            
            if not stats:
                stats = {'available': False, 'error': 'RPC starting up...'}
        except Exception as e:
            stats = {'available': False, 'error': str(e)}
            
    return render(request, 'node_control/dashboard.html', {
        'config': config,
        'service_status': service_status,
        'stats': stats,
        'config_form': NodeConfigurationForm(instance=config),
    })

def configuration(request):
    if request.method == 'POST':
        config = NodeConfiguration.get_config()
        form = NodeConfigurationForm(request.POST, instance=config)
        if form.is_valid():
            form.save()
            messages.success(request, 'Configuration Updated Successfully.')
            
            if monerod_service.status()['running']:
                messages.info(request, 'Daemon is running. Restart to apply new network settings.')
        else:
            messages.error(request, 'Invalid Configuration Data.')
            
    return redirect('dashboard')

@require_POST
def start_node(request):
    config = NodeConfiguration.get_config()
    result = monerod_service.start(config)
    messages.info(request, result.get('message', 'Start command issued.'))
    return redirect('dashboard')

@require_POST
def stop_node(request):
    result = monerod_service.stop()
    messages.info(request, result.get('message', 'Stop command issued.'))
    return redirect('dashboard')

@require_POST
def restart_node(request):
    config = NodeConfiguration.get_config()
    result = monerod_service.restart(config)
    messages.info(request, result.get('message', 'Restart command issued.'))
    return redirect('dashboard')
