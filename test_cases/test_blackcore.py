'''
    黑核接口项目的pytest测试执行：
        1. 基于pytest实现对测试用例的管理行为
        2. 定义Fixture，提升代码的维护性
        3. 关联Fixture和业务流程，设计我们的测试用例
        4. 结合allure测试报告组件，实现对用例的内容完整性描述
'''
import allure
import pytest

from class35_interface_pytest.conf.set_conf import yaml_read, write_conf


# @pytest.mark.parametrize('set_env', ['Test_Env'], indirect=True)  # 配置set_env的参数内容
# @pytest.mark.parametrize('data', yaml_read('../test_data/login.yaml'))
# def test_login(api, set_env, data):
#     print(api.request(**data['login']).text)
#
#
# def test_info(api):
#     print(api.env)


@allure.epic('实现用户登录到获取用户信息的业务流程')
@allure.feature('基于已登录用户的token，实现关联信息的获取')
@allure.story('实现用户登录操作')
@allure.title('Login测试用例执行')
@allure.step('Login操作步骤')
@pytest.mark.parametrize('set_env', ['Test_Env'], indirect=True)  # 配置set_env的参数内容
@pytest.mark.parametrize('data', yaml_read('../test_data/login.yaml'))
def test_login(api, set_env, data):
    try:
        with allure.step('1. 调用登录请求'):
            res = api.request(**data['login'])
        with allure.step('2. 解析响应结果'):
            print(res.json())
        with allure.step('3. 提取token数据，保存至ini文件之中'):
            write_conf('data', 'token', api.get_text(res.json(), 'token'))
    except:  # 以防代码出现报错
        with allure.step('操作失败，出现异常'):
            raise


@allure.epic('实现用户登录到获取用户信息的业务流程')
@allure.feature('基于已登录用户的token，实现关联信息的获取')
@allure.story('实现用户信息获取')
@allure.title('user_info测试用例执行')
@allure.step('user_info操作步骤')
# @pytest.mark.parametrize('set_env', ['Test_Env'], indirect=True)  # 配置set_env的参数内容
@pytest.mark.parametrize('data', yaml_read('../test_data/login.yaml'))
def test_user_info(api, data, api_teardown):
    with allure.step('1. 发送获取用户信息请求'):
        res = api.request(**data['userInfo'])
    with allure.step('2. 查看最终响应结果'):
        print(res.json())


if __name__ == '__main__':
    pytest.main(['-sv'])
