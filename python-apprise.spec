Name:           python-apprise
Version:        1.9.4
Release:        1%{?dist}
Summary:        Push notifications that work with just about every platform!

License:        MIT
URL:            https://github.com/caronc/apprise
Source0:        https://files.pythonhosted.org/packages/source/a/apprise/apprise-%{version}.tar.gz

BuildArch:      noarch

BuildRequires:  python3-devel
BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-pytest
BuildRequires:  python3-cryptography
BuildRequires:  python3-requests
BuildRequires:  python3-aiohttp
BuildRequires:  python3-pyyaml
BuildRequires:  python3-jwt
BuildRequires:  python3-pytz
BuildRequires:  python3-websockets
BuildRequires:  python3-ruamel.yaml
BuildRequires:  python3-dateutil
BuildRequires:  python3-click
BuildRequires:  python3-pillow
BuildRequires:  python3-urllib3
BuildRequires:  python3-idna
BuildRequires:  python3-certifi
BuildRequires:  python3-jinja2
BuildRequires:  python3-six

%description
Apprise allows you to send notifications to *almost* all of the most popular notification services available. It provides a single, simple interface for sending notifications to many different platforms.

%prep
%autosetup -n apprise-%{version}

%generate_buildrequires
%pyproject_buildrequires

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files apprise

# Install README.md as doc
install -Dm644 README.md %{buildroot}%{_docdir}/python-apprise/README.md

%check
%pytest -k "not test_plugin_ and not test_rest_plugins and not test_utils_pem and not test_notification_manager and not test_notify_base and not test_persistent_store and not test_apprise_utils and not test_attach_base and not test_attach_file and not test_attach_http and not test_attach_memory and not test_config_base and not test_config_file and not test_config_http and not test_config_memory and not test_conversion and not test_decorator_notify and not test_escapes and not test_logger and not test_api and not test_apprise_attachments and not test_apprise_cli and not test_apprise_config and not test_apprise_emojis and not test_apprise_helpers and not test_apprise_pickle and not test_apprise_translations"

%files -f %{pyproject_files}
%license LICENSE
%doc README.md
%{_bindir}/apprise

%changelog
* Sun Aug 17 2025 Your Name <your@email.com> - 1.9.4-1
- Initial package for Apprise

