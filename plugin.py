from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.utils.translation import gettext as _

from app.plugins import Menu, MountPoint, PluginBase


class Plugin(PluginBase):
    def main_menu(self):
        return [Menu(_("RTK GCP"), self.public_url(""), "fa fa-crosshairs fa-fw")]

    def app_mount_points(self):
        @login_required
        def index(request):
            return render(request, self.template_path("index.html"))

        return [MountPoint("$", index)]

    def include_css_files(self):
        return ["style.css"]
