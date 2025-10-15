from agio_launcher.application import application
from agio_launcher.plugins import base_application_plugin


class NukeApplicationPlugin(base_application_plugin.ApplicationPlugin):
    """Main Nuke application plugin"""
    name = 'nuke_app'
    app_name = 'nuke'
    app_group = 'nuke'
    app_mode = 'default'
    icon = 'nuke/nuke.png'
    bin_path = 'Nuke{version}'

    def get_bin_basename(self, app: application.AApplication):
        basename = super().get_bin_basename(app)
        return basename.split('v')[0]


class NukeApplicationXModePlugin(NukeApplicationPlugin):
    name = 'nuke_x_app'
    app_mode = 'x'
    app_mode_label = 'NukeX'

    def get_launch_args(self, app: application.AApplication, default_args: list = None) -> tuple|list|None:
        args = ['--x']
        if default_args:
            args.extend(default_args)
        return args


class NukeApplicationStudioModePlugin(NukeApplicationPlugin):
    """NukeX mode plugin"""
    name = 'nuke_studio_app'
    app_mode = 'studio'
    app_mode_label = 'NukeStudio'

    def get_launch_args(self, app: application.AApplication, default_args: list = None) -> tuple|list|None:
        args = ['--studio']
        if default_args:
            args.extend(default_args)
        return args


class NukeApplicationPythonModePlugin(NukeApplicationPlugin):
    """Shell mode plugin"""
    name = 'nuke_python_app'
    app_mode = 'python'
    bin_path = 'python3'
    app_mode_label = 'Python Shell'
