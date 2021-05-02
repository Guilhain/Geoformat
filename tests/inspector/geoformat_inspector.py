import glob
from pathlib import Path


def iterate_over_directory_in_geoformat_module(p):
    # get dir
    dir_list = [x for x in p.iterdir() if x.is_dir() and x.name != '__pycache__']

    if dir_list:
        for dir in dir_list:
            dir_list += iterate_over_directory_in_geoformat_module(p=dir)

    return dir_list

def get_relative_path(path, origin_path):
    return '/'.join(path.parts[len(origin_path.parts):])



class GeoformatInspector():

    def __init__(self, path=None):
        self.root_path = Path(__file__).parent.parent.parent.joinpath()
        self.geoformat_dir = self.root_path.joinpath('geoformat_lib')
        self.tests_dir = self.root_path.joinpath('tests')
        self.tests_geoformat_lib_dir = self.root_path.joinpath('tests/geoformat_lib')


    def check_tests_structure(self):
        dir_list = iterate_over_directory_in_geoformat_module(p=self.geoformat_dir)

        for dir_path in dir_list:
            relative_dir_part = get_relative_path(path=dir_path, origin_path=self.geoformat_dir)
            relativ_part_path = Path(relative_dir_part)
            test_geoformat_lib_dir_path = self.tests_geoformat_lib_dir.joinpath(relativ_part_path)
            if test_geoformat_lib_dir_path.is_dir() is False:
                print('tests dir {} missing !'.format(relativ_part_path))

    def get_function_in_geoformat_module(self, geoformat_module_import_path):

        print(geoformat_module_import_path)
        mod = __import__(geoformat_module_import_path)
        print(mod)
        mod_obj = [obj for obj in dir(mod) if not obj.startswith('__')]
        print(mod_obj)


    def check_tests_function(self):
        dir_list = iterate_over_directory_in_geoformat_module(p=self.geoformat_dir)
        for dir_path in dir_list:
            py_path_list = [path for path in dir_path.glob('*.py') if path.name != "__init__.py"]
            if py_path_list:
                for py_path in py_path_list:
                    relative_py_path_str = get_relative_path(path=py_path, origin_path=self.root_path)
                    relative_py_path = Path(relative_py_path_str)
                    relative_py_path_str_for_import = '.'.join(relative_py_path.parts).replace('.py', '')
                    self.get_function_in_geoformat_module(geoformat_module_import_path=relative_py_path_str_for_import)
                    break
                break








if __name__ == '__main__':
    inspector = GeoformatInspector()
    inspector.check_tests_structure()
    inspector.check_tests_function()