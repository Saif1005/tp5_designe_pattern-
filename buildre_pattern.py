'''
  Le Builder Pattern est utile quand :

un objet a beaucoup d’attributs optionnels ;

on veut éviter un constructeur avec trop de paramètres ;

on veut rendre la création d’objets plus lisible et fluide (style fluent interface).

  Structure du pattern : 

Product → l’objet final à construire.

Builder → définit les étapes de construction.

ConcreteBuilder → implémente les étapes concrètes.

Director (optionnel) → orchestre la construction selon un ordre précis.
'''

class DataPipeline: 
    def __init__(self ,cleaning=None, normalization=None, feature_selection=None,
transformation=None):
        self.cleaning = cleaning
        self.normalization = normalization
        self.feature_selection = feature_selection
        self.transformation = transformation

    def show_pipeline(self): 
        return f"DataPipeline(cleaning={self.cleaning}, normalization={self.normalization}, feature_selection={self.feature_selection}, transformation={self.transformation})"
    


class DataPipelineBuilder:
    def __init__(self):
        self.cleaning = None
        self.normalization = None
        self.feature_selection = None
        self.transformation = None

    def set_cleaning(self, cleaning):
        self.cleaning = cleaning
        return self
    def set_normalization(self, normalization):
        self.normalization = normalization
        return self
    def set_feature_selection(self, feature_selection):
        self.feature_selection = feature_selection
        return self
    def set_transformation(self, transformation):
        self.transformation = transformation
        return self
    def build(self):
        return DataPipeline(
            cleaning=self.cleaning,
            normalization=self.normalization,
            feature_selection=self.feature_selection,
            transformation=self.transformation
        )
        

#Créer pipeline1 avec : removeNulls, minMax, PCA, logTransform

pipeline1 = DataPipelineBuilder()\
    .set_cleaning("removeNulls")\
    .set_normalization("minMax")\
    .set_feature_selection("PCA")\
    .set_transformation("logTransform")\
    .build()
#Créer pipeline2 avec : fillMean, zScore, SelectKBest, sqrtTransform

pipeline2 = DataPipelineBuilder()\
    .set_cleaning("fillMean")\
    .set_normalization("zScore")\
    .set_feature_selection("SelectKBest")\
    .set_transformation("sqrtTransform")\
    .build()    


#Afficher les pipelines

print(pipeline1.show_pipeline())

print(pipeline2.show_pipeline())


#Créer 3 pipelines avec Builder

pipeline3 = DataPipelineBuilder()\
    .set_cleaning("removeDuplicates")\
    .set_normalization("robustScaler")\
    .set_feature_selection("LDA")\
    .set_transformation("BoxCox")\
    .build()


#2. Cloner au moins un pipeline et modifier une étape


clone_pipeline3 = DataPipelineBuilder()\
    .set_cleaning(pipeline3.cleaning)\
    .set_normalization(pipeline3.normalization)\
    .set_feature_selection(pipeline3.feature_selection)\
    .set_transformation("YeoJohnson")\
    .build()    


