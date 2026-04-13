'''
    测试执行中的Fixture定义
'''
import pytest

from class35_interface_pytest.api_keys.api_keys import ApiKeys
from class35_interface_pytest.conf.set_conf import write_conf


# 整个测试过程都是基于该api对象实现的请求模拟，所以api对象可定义为session级别。

# 通过定义不同环境的api对象，满足到不同环境的实际测试需求。
# @pytest.fixture(scope='session')
# def test_api():
#     return ApiKeys('Test_Env')
#
#
# @pytest.fixture(scope='session')
# def dev_api():
#     return ApiKeys('Dev_Env')


@pytest.fixture(scope='session')
def api():
    api = ApiKeys()
    return api


# 配置api对象的环境：实现不同测试环境的切换操作。
@pytest.fixture(scope='session')
def set_env(request, api):
    env = request.param
    api.set_env(env)


# 定义api的teardown， 用于清空脏数据
@pytest.fixture()
def api_teardown(request):
    def api_teardown_finalizer():
        write_conf('data', 'token', '')

    request.addfinalizer(api_teardown_finalizer)
