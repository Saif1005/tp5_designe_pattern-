'''
  Le Prototype Pattern consiste à :

Créer un nouvel objet en dupliquant (clonant) un objet déjà existant appelé prototype.

Cela est particulièrement utile lorsque :

la création d’un objet est coûteuse (en calcul, mémoire, initialisation complexe) ;

on veut garder la configuration exacte d’un objet existant ;

on veut instancier dynamiquement des objets sans connaître leur classe exacte.


  Structure du Pattern : 

1 Prototype (interface)
→ définit la méthode clone().

2  ConcretePrototype (implémentation)
→ implémente clone() pour copier ses propres attributs.

3  Client
→ demande une copie à partir d’un prototype déjà enregistré.

'''

import copy


class DataPipelinePrototype:
    def __init__(self, cleaning, normalization, feature_selection,
                 transformation):
        self.cleaning = cleaning
        self.normalization = normalization
        self.feature_selection = feature_selection
        self.transformation = transformation

    def show_pipeline(self):
        return f"DataPipeline(cleaning={self.cleaning}, normalization={self.normalization}, feature_selection={self.feature_selection}, transformation={self.transformation})"

    def clone(self):
        return copy.copy(self)  
    

#Créer original_pipeline avec logTransform
original_pipeline = DataPipelinePrototype(
    cleaning="TextCleaner",
    normalization="Normalizer",
    feature_selection="PCA",
    transformation="LogTransform"
)
#Cloner en clone_pipeline et changer transformation en sqrtTransform

clone_pipeline = original_pipeline.clone()
clone_pipeline.transformation = "SqrtTransform"     
print("Original Pipeline:", original_pipeline.show_pipeline())
print("Cloned Pipeline:", clone_pipeline.show_pipeline())


