%global debug_package %{nil}
%{!?rfver:%global rfver 1.3.0~beta.1}

Name:           dashfiles
Version:        %{rfver}
Release:        1%{?dist}
Summary:        A file manager that never waits on the disk
License:        MIT
URL:            https://github.com/jomerventolero/dashfiles
Source0:        dashfiles
Source2:        dashfiles.desktop
Source3:        dashfiles.png
Source4:        dashfiles.svg
Source5:        copyright

# The binaries are built beforehand for the machine that runs rpmbuild, so the package takes its architecture (issue 3943)
ExclusiveArch:  x86_64 aarch64
# Loaded at run time, so rpm does not find them by itself: the Vulkan loader and Wayland/EGL for drawing,
# and a font (with none at all the window cannot start). File and font() names work on Fedora and openSUSE.
Requires:       libvulkan.so.1()(64bit)
Requires:       libwayland-client.so.0()(64bit)
Requires:       libwayland-egl.so.1()(64bit)
Requires:       libEGL.so.1()(64bit)
Requires:       fontconfig
Requires:       font(dejavusans)
Recommends:     (mesa-vulkan-drivers or libvulkan_intel or libvulkan_radeon or libvulkan_lvp)
Recommends:     /usr/bin/gio
Recommends:     /usr/bin/xdg-open

%description
dashfiles is a file manager that never waits on the disk: tabs, dual panes,
archives that open like folders and previews.
This package is the Linux port; Windows-only integrations are stubbed.

%prep
%build

%install
rm -rf %{buildroot}
install -d %{buildroot}%{_bindir}
install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/dashfiles
install -d %{buildroot}%{_datadir}/applications
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/applications/dashfiles.desktop
install -d %{buildroot}%{_datadir}/icons/hicolor/256x256/apps
install -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/dashfiles.png
install -d %{buildroot}%{_datadir}/icons/hicolor/scalable/apps
install -m 0644 %{SOURCE4} %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/dashfiles.svg
install -d %{buildroot}%{_datadir}/doc/dashfiles
install -m 0644 %{SOURCE5} %{buildroot}%{_datadir}/doc/dashfiles/copyright

%files
%{_bindir}/dashfiles
%{_datadir}/applications/dashfiles.desktop
%{_datadir}/icons/hicolor/256x256/apps/dashfiles.png
%{_datadir}/icons/hicolor/scalable/apps/dashfiles.svg
%{_datadir}/doc/dashfiles/copyright

%changelog
* Tue Dec 15 2026 Moses Olabhele Esangbedo <mesangbedo@gmail.com> - 1.3.0~beta.1-1
- Initial Linux RPM package
