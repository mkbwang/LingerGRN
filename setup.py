from setuptools import setup

setup(
    name='LingerGRN',
    version='1.107',
    description='Gene regulatory network inference (original author qyyuan)',
    author='Mukai Wang',
    author_email='wangmk@umich.edu',
    packages=['LingerGRN'],
    license="MIT",
    url='https://github.com/mkbwang/LingerGRN',
    install_requires=[
        'torch',
        'scipy',
        'numpy',
        'pandas',
        'shap',
        'scikit-learn',
        'joblib',
        'matplotlib',
        'seaborn',
        'statsmodels',
        'umap-learn',
        'scanpy',
        'anndata',
        'pybedtools',
    ],
)