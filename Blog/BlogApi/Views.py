from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Blogs
from .Serializers import PostSerializer
from .Serializers import RegisterSerializer
from .Serializers import LoginSerializer

@api_view(['GET', 'POST'])
def blog_list(request):
    if request.method == 'GET':
        blogs = Blogs.objects.all()
        serializer = PostSerializer(blogs, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = PostSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PUT', 'DELETE'])
def post_detail(request, id):
    try:
        blog = Blogs.objects.get(pk=id)
    except Blogs.DoesNotExist:
        return Response({"error": "Not found"}, status=status.HTTP_404_NOT_FOUND)

    # GET single post
    if request.method == 'GET':
        serializer = PostSerializer(blog)
        return Response(serializer.data)

    # UPDATE post
    elif request.method == 'PUT':
        serializer = PostSerializer(blog, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    # DELETE post
    elif request.method == 'DELETE':
        blog.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



@api_view(['Post'])
def Register_user(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors)


@api_view(['POST'])
def Login_user(request):
    serializer = LoginSerializer(data=request.data)
    if serializer.is_valid():
        return Response({"msg:login sucessful"})
    return Response(serializer.errors)