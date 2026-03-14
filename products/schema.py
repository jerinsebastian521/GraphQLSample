import graphene
from graphene_django import DjangoObjectType
from .models import Product
from django.core.exceptions import ObjectDoesNotExist

class ProductType(DjangoObjectType):
    class Meta:
        model = Product
        fields = "__all__"


class Query(graphene.ObjectType):

    all_products = graphene.List(ProductType)
    product_by_id = graphene.Field(ProductType, id=graphene.Int())

    def resolve_all_products(root, info):
        return Product.objects.all()

    def resolve_product_by_id(root, info, id):
        return Product.objects.get(id=id)

# class CreateProduct(graphene.Mutation):

#     class Arguments:
#         name = graphene.String()
#         description = graphene.String()
#         price = graphene.Decimal()

#     product = graphene.Field(ProductType)

#     def mutate(self, info, name, description, price):
#         product = Product(
#             name=name,
#             description=description,
#             price=price
#         )
#         product.save()
#         return CreateProduct(product=product)
class ProductInput(graphene.InputObjectType):
    name = graphene.String(required=True)
    description = graphene.String()
    price = graphene.Decimal(required=True)
class CreateProduct(graphene.Mutation):

    class Arguments:
        input = ProductInput(required=True)

    product = graphene.Field(ProductType)

    def mutate(self, info, input):

        product = Product.objects.create(
            name=input.name,
            description=input.description,
            price=input.price
        )

        return CreateProduct(product=product)

class UpdateProduct(graphene.Mutation):

    class Arguments:
        id = graphene.Int(required=True)
        name = graphene.String()
        description = graphene.String()
        price = graphene.Decimal()

    product = graphene.Field(ProductType)

    def mutate(self, info, id, name=None, description=None, price=None):

        try:
            product = Product.objects.get(id=id)
        except ObjectDoesNotExist:
            raise Exception("Product not found")

        if name:
            product.name = name
        if description:
            product.description = description
        if price:
            product.price = price

        product.save()

        return UpdateProduct(product=product)

    
class DeleteProduct(graphene.Mutation):

    class Arguments:
        id = graphene.Int(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        try:
            product = Product.objects.get(id=id)
            product.delete()
            return DeleteProduct(success=True)
        except Product.DoesNotExist:
            return DeleteProduct(success=False)

class DeleteProduct(graphene.Mutation):

    class Arguments:
        id = graphene.Int(required=True)

    success = graphene.Boolean()

    def mutate(self, info, id):
        try:
            product = Product.objects.get(id=id)
            product.delete()
            return DeleteProduct(success=True)
        except Product.DoesNotExist:
            return DeleteProduct(success=False)
        
class Mutation(graphene.ObjectType):
    create_product = CreateProduct.Field()
    update_product = UpdateProduct.Field()
    delete_product = DeleteProduct.Field()