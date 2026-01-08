from .models import NodeConfiguration
from .forms import NodeConfigurationForm

def config_form_processor(request):
#    config = NodeConfiguration.get_config()
    def config_context(request):
        try:
            config = NodeConfiguration.get_config()
        except Exception:
            config = None
        return {'config': config}

    form = NodeConfigurationForm(instance=config)
    return {'config_form': form}
