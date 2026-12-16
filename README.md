```bash
cd butterfly-api
git init
git lfs install
git lfs track "*.keras"
git add .gitattributes
git add .
git commit -m "Butterfly CNN API"
git branch -M main
git remote add origin https://github.com/winjher/butterfly-api.git
git push -u origin main
```


#PRETTYLEP
"Species Identified"
"Life Stages Classified"
"Larval Diseases Classified"
"Pupae Defects Classified"
Columns in df: Index(['timestamp', 'analysis_type', 'user', 'predicted_species',
       'species_confidence', 'predicted_stage', 'stage_confidence',
       'predicted_disease', 'disease_confidence', 'predicted_defect',
       'defect_confidence'],
      dtype='object')
Columns in df: Index(['timestamp', 'analysis_type', 'user', 'predicted_species',
       'species_confidence', 'predicted_stage', 'stage_confidence',
       'predicted_disease', 'disease_confidence', 'predicted_defect',
       'defect_confidence'],
      dtype='object')
Columns in df: Index(['timestamp', 'analysis_type', 'user', 'predicted_species',
       'species_confidence', 'predicted_stage', 'stage_confidence',
       'predicted_disease', 'disease_confidence', 'predicted_defect',
       'defect_confidence'],
      dtype='object')
Columns in df: Index(['timestamp', 'analysis_type', 'user', 'predicted_species',
       'species_confidence', 'predicted_stage', 'stage_confidence',
       'predicted_disease', 'disease_confidence', 'predicted_defect',
       'defect_confidence'],
      dtype='object')

df=pd.read_csv("./ai_classifications.csv")
print("Columns in df:",df.columns)
fig = px.histogram(df, x="predicted_species", title="Species Classification Distribution", labels={"predicted_species": "Butterfly Species"}, color_discrete_sequence=['#636EFA'])
            st.plotly_chart(fig)

df=pd.read_csv("./ai_classifications.csv")
print("Columns in df:",df.columns)
fig = px.histogram(df, x="predicted_stage", title="Larval Diseases Classification Distribution", labels={"predicted_species": "Butterfly Species"}, color_discrete_sequence=['#636EFA'])
st.plotly_chart(fig)

df=pd.read_csv("./ai_classifications.csv")
print("Columns in df:",df.columns)
fig = px.histogram(df, x="predicted_defect", title="Pupae Defects Classification Distribution", labels={"predicted_species": "Butterfly Species"}, color_discrete_sequence=['#636EFA'])
st.plotly_chart(fig)

df=pd.read_csv("./ai_classifications.csv")
print("Columns in df:",df.columns)
fig = px.histogram(df, x="predicted_disease", title="Life Stages Classification Distribution", labels={"predicted_species": "Butterfly Species"}, color_discrete_sequence=['#636EFA'])
st.plotly_chart(fig)



# Please enter the commit message for your changes. Lines starting
# with '#' will be ignored, and an empty message aborts the commit.
#
# On branch master
#
# Initial commit
#
# Changes to be committed:
#	new file:   .devcontainer/devcontainer.json
#	new file:   .dockerignore
#	new file:   .gitattributes
#	new file:   Data/__init__.py
#	new file:   Data/__pycache__/__init__.cpython-310.pyc
#	new file:   Data/__pycache__/__init__.cpython-313.pyc
#	new file:   Data/__pycache__/butterfly_species_info.cpython-310.pyc
#	new file:   Data/__pycache__/butterfly_species_info.cpython-313.pyc
#	new file:   Data/breeding_difficulty.csv
#	new file:   Data/butterfly_info.csv
#	new file:   Data/butterfly_species_classifications.csv
#	new file:   Data/butterfly_species_info.py
#	new file:   Data/butterfly_species_records.csv
#	new file:   Data/environmental_requirements.csv
#	new file:   Data/larval_disease_records.csv
#	new file:   Data/larvaldiseases_classifications.csv
#	new file:   Data/life_stages_records.csv
#	new file:   Data/lifestages_classifications.csv
#	new file:   Data/pupae_defects_records.csv
#	new file:   Data/pupaedefects_classifications.csv
#	new file:   Dockerfile
#	new file:   LICENSE
#	new file:   LepVision.pem
#	new file:   PrettyLep.py
#	new file:   README.md
#	new file:   ai_classifications.csv
#	new file:   ai_larval_stages_classification.csv
#	new file:   app.py
#	new file:   breeding_batches.csv
#	new file:   breeding_log.csv
#	new file:   breeding_tasks.csv
#	new file:   freeze
#	new file:   icon/bg.jpg
#	new file:   icon/bg.png
#	new file:   icon/bgbutterfly.jpg
#	new file:   json/model_Butterfly_Species.json
#	new file:   json/model_Larval_Disease.json
#	new file:   json/model_Larval_Stages.json
#	new file:   json/model_Pupae_Defects.json
#	new file:   model/Life_Stages.json
#	new file:   model/Resnet50.ipynb
#	new file:   model/model_Butterfly_Species.h5
#	new file:   model/model_Butterfly_Species.ipynb
#	new file:   model/model_Butterfly_Species.keras
#	new file:   model/model_Larval_Diseases.h5
#	new file:   model/model_Larval_Diseases.ipynb
#	new file:   model/model_Larval_Stages.h5
#	new file:   model/model_Larval_Stages.ipynb
#	new file:   model/model_Larval_Stages.keras
#	new file:   model/model_Laval_Diseases.keras
#	new file:   model/model_Life_Stages.h5
#	new file:   model/model_Life_Stages.ipynb
#	new file:   model/model_Life_Stages.keras
#	new file:   model/model_Pupae_Defects.h5
#	new file:   model/model_Pupae_Defects.ipynb
#	new file:   model/model_Pupae_Defects.keras
#	new file:   modules/LepVision_dashboard.py
#	new file:   modules/__init__.py
#	new file:   modules/__pycache__/LepVision_dashboard.cpython-313.pyc
#	new file:   modules/__pycache__/LepVision_dashboard.cpython-313.pyc.1927507921296
#	new file:   modules/__pycache__/LepVision_dashboard.cpython-313.pyc.1927508371824
#	new file:   modules/__pycache__/__init__.cpython-313.pyc
#	new file:   modules/__pycache__/__init__.cpython-313.pyc.1927510093104
#	new file:   modules/__pycache__/ai_classification.cpython-310.pyc
#	new file:   modules/__pycache__/ai_classification.cpython-310.pyc.1805403693008
#	new file:   modules/__pycache__/ai_classification.cpython-310.pyc.2940601708096
#	new file:   modules/__pycache__/ai_classification.cpython-310.pyc.2941603251456
#	new file:   modules/__pycache__/ai_classification.cpython-313.pyc
#	new file:   modules/__pycache__/ai_classification.cpython-313.pyc.2566882399760
#	new file:   modules/__pycache__/auth.cpython-310.pyc
#	new file:   modules/__pycache__/auth.cpython-313.pyc
#	new file:   modules/__pycache__/breeding_management.cpython-310.pyc
#	new file:   modules/__pycache__/breeding_management.cpython-313.pyc
#	new file:   modules/__pycache__/dashboard.cpython-313.pyc
#	new file:   modules/__pycache__/larval_stages.cpython-310.pyc
#	new file:   modules/__pycache__/larval_stages.cpython-310.pyc.1719855165520
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.1965014944304
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.2062275151472
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.2262902718832
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.2331059588432
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.2793305819216
#	new file:   modules/__pycache__/larval_stages.cpython-313.pyc.2793305821456
#	new file:   modules/__pycache__/profile_management.cpython-310.pyc
#	new file:   modules/__pycache__/profile_management.cpython-313.pyc
#	new file:   modules/__pycache__/profile_management.cpython-313.pyc.1268745906224
#	new file:   modules/ai_classification.py
#	new file:   modules/ai_classification2.py
#	new file:   modules/auth.py
#	new file:   modules/breeding_management.py
#	new file:   modules/cascading_CNN.py
#	new file:   modules/data_manager.py
#	new file:   modules/larval_dev.py
#	new file:   modules/larval_stages.py
#	new file:   modules/login.py
#	new file:   modules/profile_management.py
#	new file:   modules/pupae_yield.py
#	new file:   prettylep.pem
#	new file:   requirements-core.txt
#	new file:   requirements-dev.txt
#	new file:   requirements.txt
#	new file:   runtime.txt
#	new file:   sales_records.csv
#	new file:   twilio_service.py
#	new file:   uploaded_images/larvae/IMG_20210709_080122.jpg
#	new file:   uploaded_images/larvae/IMG_20241105_090739_207.jpg
#	new file:   uploaded_images/larvae/IMG_20250414_091541.jpg
#	new file:   uploaded_images/larvae/IMG_20250414_102356.jpg
#	new file:   uploaded_images/larvae/IMG_20250420_081455.jpg
#	new file:   uploaded_images/larvae/IMG_20250710_165420.jpg
#	new file:   uploaded_images/larvae/ants_bites (6).jpg
#	new file:   uploaded_images/larvae/gnats_bites (2).jpg
#	new file:   uploaded_images/larvae/gnats_bites (9).jpg
#	new file:   uploaded_images/pupae/03d1123a-90bc-4261-95d5-aabc6ac31296.jpg
#	new file:   uploaded_images/pupae/10_over_bend.jpg
#	new file:   uploaded_images/pupae/12_over_bend.jpg
#	new file:   uploaded_images/pupae/45302cb2-b9e8-47d0-a893-deace39e5c93 (1).jpg
#	new file:   uploaded_images/pupae/461043480_8750924938252426_1523794057326567151_n.jpg
#	new file:   uploaded_images/pupae/589c3969-2641-467e-8974-6639eedd6f5a.jpg
#	new file:   uploaded_images/pupae/9_over_bend.jpg
#	new file:   uploaded_images/pupae/9_stretch_mark.jpg
#	new file:   uploaded_images/pupae/IMG_20250426_095559.jpg
#	new file:   uploaded_images/pupae/deformedBody91.jpg
#	new file:   uploaded_images/pupae/gnats_bites (9).jpg
#	new file:   uploaded_images/pupae/stretch_mark26.jpg
#	new file:   uploaded_images/pupae/stretch_mark27.jpg
#	new file:   uploaded_images/species/130004.jpg
#	new file:   uploaded_images/species/461043480_8750924938252426_1523794057326567151_n.jpg
#	new file:   uploaded_images/species/461234267_8724557570889163_1819988569440230639_n.jpg
#	new file:   uploaded_images/species/461261594_8750924414919145_8891902018163006554_n.jpg
#	new file:   uploaded_images/species/508284334_695213386646078_6517676106287939924_n.jpg
#	new file:   uploaded_images/species/519691315_17886207906321301_8127592800435524827_n.jpg
#	new file:   uploaded_images/species/521165043_1440729030510050_7527745642527864705_n.jpg
#	new file:   uploaded_images/species/521555494_10163047398276131_6631474115749555485_n.jpg
#	new file:   uploaded_images/species/522407013_24093836286892187_1641429098190511049_n.jpg
#	new file:   uploaded_images/species/522565524_24514727781514775_2269374082670230812_n.jpg
#	new file:   uploaded_images/species/Common Lime7.jpg
#	new file:   uploaded_images/species/Golden Birdwing_MALE 9.jpg
#	new file:   uploaded_images/species/Great Eggfly 23.jpg
#	new file:   uploaded_images/species/Great Eggfly 6.jpg
#	new file:   uploaded_images/species/IMG_20231225_092704_823.jpg
#	new file:   uploaded_images/species/IMG_20231225_092910_858.jpg
#	new file:   uploaded_images/species/IMG_20231225_092935_730.jpg
#	new file:   uploaded_images/species/IMG_20231227_130658_314.jpg
#	new file:   uploaded_images/species/IMG_20241105_090812_266.jpg
#	new file:   uploaded_images/species/IMG_20250419_173324.jpg
#	new file:   uploaded_images/species/IMG_20250419_173328.jpg
#	new file:   uploaded_images/species/IMG_20250419_173342.jpg
#	new file:   uploaded_images/species/IMG_20250710_165417.jpg
#	new file:   uploaded_images/species/Pink Rose 15.jpeg
#	new file:   uploaded_images/species/f0ce3ac1-ff82-4c98-8381-de056eb492ca.jpg
#	new file:   uploaded_images/species/sample_overbend.jpg
#	new file:   uploaded_images/stages/33a219ff-0ac1-49a1-b9c5-fa78651684a1.jpg
#	new file:   uploaded_images/stages/461173697_1262194961633590_1843996460025245608_n.jpg
#	new file:   uploaded_images/stages/461327177_1262195178300235_4586474169760590502_n.jpg
#	new file:   uploaded_images/stages/508200055_695213726646044_677301579199231792_n.jpg
#	new file:   uploaded_images/stages/516077964_3992579364390082_8612355342194832251_n.jpg
#	new file:   uploaded_images/stages/518110463_3992579297723422_3733651293966008513_n.jpg
#	new file:   uploaded_images/stages/521165043_1440729030510050_7527745642527864705_n.jpg
#	new file:   uploaded_images/stages/521559197_17886045255321301_5640514450396835644_n.jpg
#	new file:   uploaded_images/stages/522407013_24093836286892187_1641429098190511049_n.jpg
#	new file:   uploaded_images/stages/522565524_24514727781514775_2269374082670230812_n.jpg
#	new file:   uploaded_images/stages/524134175_1109493647743024_5577623569540569527_n.jpg
#	new file:   uploaded_images/stages/Common_Mime_clytia.jpeg
#	new file:   uploaded_images/stages/IMG_20231225_092807_677.jpg
#	new file:   uploaded_images/stages/IMG_20231225_092935_730.jpg
#	new file:   uploaded_images/stages/IMG_20250419_173324.jpg
#	new file:   uploaded_images/stages/IMG_20250912_153407.jpg
#	new file:   uploaded_images/stages/Pink Rose 13.jpeg
#	new file:   uploaded_images/stages/dzn.jpg
#	new file:   uploaded_images/stages/lime-swallowtail-butterfly-papilio-demoleus-asia-and-australia-pupae-K6BHGM.jpg
#	new file:   users.db
#	new file:   utils/__init__.py
#	new file:   utils/__pycache__/__init__.cpython-310.pyc
#	new file:   utils/__pycache__/__init__.cpython-313.pyc
#	new file:   utils/__pycache__/csv_handlers.cpython-310.pyc
#	new file:   utils/__pycache__/csv_handlers.cpython-313.pyc
#	new file:   utils/csv_handlers.py
#	new file:   utils/image_processing.py
#
