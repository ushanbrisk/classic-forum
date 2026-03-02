#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
from app import create_app

# 创建应用实例
app = create_app(os.environ.get('FLASK_CONFIG', 'development'))

if __name__ == '__main__':
    # 运行开发服务器
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=True
    )
