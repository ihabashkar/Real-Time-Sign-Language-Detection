# This is me attempting to recreate the jupyter notebook in python because
# it won't run on my pc and I'm lazy
 

# Run each section 1 at at time. After a section is run, comment it out before 
# running the next one

# First block / Create Setup Paths and label paths -- Keep this uncommented, the paths are needed

WORKSPACE_PATH = 'Tensorflow/workspace'
SCRIPTS_PATH = 'Tensorflow/scripts'
APIMODEL_PATH = 'Tensorflow/models'
ANNOTATION_PATH = WORKSPACE_PATH+'/annotations'
IMAGE_PATH = WORKSPACE_PATH+'/images'
MODEL_PATH = WORKSPACE_PATH+'/models'
PRETRAINED_MODEL_PATH = WORKSPACE_PATH+'/pre-trained-models'
CONFIG_PATH = MODEL_PATH+'my_ssd_mobnet/pipline.config'
CHECKPOINT_PATH = MODEL_PATH+'/my_ssd_mobnet/'


# labels = [
#     {'name':'Hello', 'id':1},
#     {'name':'Yes', 'id':2},
#     {'name':'No', 'id':3},
#     {'name':'Thank You', 'id':4},
#     {'name':'I Love You', 'id':5}
# ]

# with open(ANNOTATION_PATH + '/label_map.pbtxt', 'w') as f:
#     for label in labels:
#         f.write('item { \n')
#         f.write('\tname:\'{}\'\n'.format(label['name']))
#         f.write('\tid:{}\n'.format(label['id']))
#         f.write('}\n')



# Next Block --> Create TF Records

import os

# Train TFRecord generation command
os.system(
    f'python {SCRIPTS_PATH}/generate_tfrecord.py '
    f'-x {IMAGE_PATH}/train '
    f'-l {ANNOTATION_PATH}/label_map.pbtxt '
    f'-o {ANNOTATION_PATH}/train.record'
)

# Test TFRecord generation command
os.system(
    f'python {SCRIPTS_PATH}/generate_tfrecord.py '
    f'-x {IMAGE_PATH}/test '
    f'-l {ANNOTATION_PATH}/label_map.pbtxt '
    f'-o {ANNOTATION_PATH}/test.record'
)

# Third Block --> Download TF Models