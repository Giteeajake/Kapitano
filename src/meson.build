pkgdatadir = get_option('prefix') / get_option('datadir') / meson.project_name()
moduledir = pkgdatadir / 'stelaro'
appdatadir = get_option('prefix') / get_option('datadir') / 'data'

gnome = import('gnome')

gnome.compile_resources('stelaro',
  'stelaro.gresource.xml',
  gresource_bundle: true,
  install: true,
  install_dir: pkgdatadir,
)

python = import('python')

conf = configuration_data()
conf.set('PYTHON', python.find_installation('python3').full_path())
conf.set('VERSION', meson.project_version())
conf.set('localedir', get_option('prefix') / get_option('localedir'))
conf.set('pkgdatadir', pkgdatadir)
conf.set('moduledir', moduledir)
conf.set('appdatadir', appdatadir)

configure_file(
  input: 'stelaro.in',
  output: 'stelaro',
  configuration: conf,
  install: true,
  install_dir: get_option('bindir'),
  install_mode: 'r-xr-xr-x'
)

build_config_file = configure_file(
  input: 'config/build_config.py.in',
  output: 'build_config.py',
  configuration: conf,
  install: false,
)

stelaro_sources = [
  '__init__.py',
  'main.py',
  'actions/app_actions.py',
  'config/app_config.py',
  'config/paths_config.py',
  'config/ui_config.py',
  'dialogues/about_dialog.py',
  'resources/style.css',
  'utils/i18n.py',
  'utils/sky.py',
  'widgets/constellation_view.py',
  'widgets/study_timer.py',
  'widgets/window.py'
]

install_data(stelaro_sources, install_dir: moduledir)

install_data(build_config_file, install_dir: moduledir)