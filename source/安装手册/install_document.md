# install_document

module load sghpcdas/25.6 
conda init bash
source ~/.bashrc
module load sghpc-mpi-gcc/26.3

conda create -n onescience311 python=3.11

git clone -b dev https://gitee.com/hpccube/onescience.git

pip install https://download.sourcefind.cn:65024/directlink/4/pytorch/DAS1.7/torch-2.5.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/vision/DAS1.7/torchvision-0.20.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/file/4/apex/DAS1.6/apex-1.4.0+das.opt1.dtk25041-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/onnxruntime/DAS1.7/onnxruntime-1.19.2+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax-0.4.34+das.opt1.dtk25042-py3-none-any.whl
pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_pjrt-0.4.34+das.opt1.dtk25042-py3-none-manylinux2014_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jax_rocm60_plugin-0.4.34+das.opt1.dtk25042-cp311-cp311-manylinux2014_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/jax/DAS1.7/jaxlib-0.4.34+das.opt1.dtk25042-cp311-cp311-manylinux2014_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/jax_triton/DAS1.7/jax_triton-0.2.0+das.opt1.dtk25042-py3-none-any.whl
pip install https://download.sourcefind.cn:65024/directlink/4/triton/DAS1.7/triton-3.1.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/transformer_engine/DAS1.7/transformer_engine-2.7.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/flash_attn/DAS1.7/flash_attn-2.6.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/file/4/fastpt/DAS1.7/fastpt-2.1.1+das.dtk25042-cp311-cp311-linux_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/4/dgl/DAS1.7/dgl-2.2.1+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/9/onesicence/dtk-25.04.2/bionemo_noodles-0.1.2-cp311-cp311-manylinux_2_28_x86_64.whl
pip install https://download.sourcefind.cn:65024/directlink/9/onesicence/dtk-25.04.2/nemo_toolkit-2.5.0rc0-py3-none-any.whl
pip install https://download.sourcefind.cn:65024/file/4/tensorflow/DAS1.7/tensorflow-2.18.0+das.opt1.dtk25042-cp311-cp311-manylinux_2_28_x86_64.whl

cd onescience
pip install -c constraints.txt .

311版本torch_scatter,torch_cluster(可能需要挂公司VPN访问，下载到本地后上传上去)
地址：http://112.11.77.146:65182/jenkins/rocm/25.04.3/sugon8.9/hpcapps_zhanghl/dist/

source /public/home/easyscience2024/.conda/envs/onescience311/bin/fastpt -E
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$CONDA_PREFIX/lib

conda activate 环境名

source ${ROCM_PATH}/cuda/env.sh

## 首先安装必要依赖包

conda install -c https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge -y make cython swig fftw doxygen conda-pack   

## 拉取代码
**http://10.4.0.1/dcutoolkit/hpcapps/openmm/-/tree/v8.0.0**
cd openmm
mkdir -p build && cd build
cmake .. -DCMAKE_INSTALL_PREFIX=../install -DOPENMM_BUILD_COMMON=ON  -DCMAKE_CXX_COMPILER=g++ -DCMAKE_C_COMPILER=gcc
make -j4
make test  # 耗时长，要测试200多个单元，可以先跳过，后面报错了在排查
make install
make PythonInstall


mkdir -p build-hip && cd build-hip
cmake ../openmm-hip/ -D OPENMM_DIR=../install -D OPENMM_SOURCE_DIR=../ -D CMAKE_INSTALL_PREFIX=../install -DCMAKE_CXX_COMPILER=g++ -DCMAKE_C_COMPILER=gcc
make -j16
make test # 耗时长，要测试200多个单元，可以先跳过，后面报错了在排查
make install

pip install args
