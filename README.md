# pairwise-accordion-height-anim

## 领域

应用开发

## 主题

折叠面板高度动画

## 说明

高度按测量后动画、嵌套按冒泡重算、懒加载按可见后重测。

## 目录

- `web/__init__.py`
- `web/accordion.py`：15 个待实现函数，当前全部抛出 `NotImplementedError`
- `tests/test_accordion.py`：15 个参数化用例
- `conftest.py`：把仓库根目录加入 `sys.path`

## 运行

```bash
python -m pytest -q
```

初始状态：15 个用例全部失败。
