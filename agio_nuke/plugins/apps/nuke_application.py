from agio.core.plugins import base_app_launcher_plugin as bp


class NukeApplicationPlugin(bp.DccApplicationPlugin):
    """Main Nuke application plugin"""
    name = 'nuke_app'
    app_name = 'nuke'
    app_groups = {'nuke'}
    app_mode = 'default'
    app_icon = 'nuke/icons/nuke.png'
    app_executable_file = 'Nuke{short_version}'

    def get_executable_name_context(self, **kwargs) -> dict:
        version = kwargs.get('version')
        if not version:
            raise ValueError('Nuke launcher require base version argument')
        short_version = version.split('v')[0]
        return {
            'short_version': short_version,
        }


class NukeApplicationXModePlugin(NukeApplicationPlugin):
    name = 'nuke_x_app'
    app_mode = 'x'

    def get_launch_args(self, settings_args: list = None) -> tuple | list | None:
        args = ['--nukex']
        if settings_args:
            args.extend(settings_args)
        return args


class NukeApplicationStudioModePlugin(NukeApplicationPlugin):
    """NukeX mode plugin"""
    name = 'nuke_studio_app'
    app_mode = 'studio'

    def get_launch_args(self, settings_args: list = None) -> tuple | list | None:
        args = ['--studio']
        if settings_args:
            args.extend(settings_args)
        return args


class NukeApplicationPythonModePlugin(NukeApplicationPlugin):
    """Shell mode plugin"""
    name = 'nuke_python_app'
    app_mode = 'python'
    app_icon = 'core/icons/python.png'
    app_executable_file = 'python3'
    app_groups = {'nuke', 'shell'}
    console_required = True
