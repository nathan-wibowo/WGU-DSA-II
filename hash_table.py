import packages
package_list = [[] for _ in range(41)]

def hash_function(package_id):
  return package_id % len(package_list)

def insert(package:packages):
    index = hash_function(package.package_id)

    for pack in package_list[index]:
       if pack.package_id == package.package_id:
          package_list[index] = package
          return True
       
    package_list[index].append(package)
    return True


def lookup(package_id):
    index = hash_function(package_id)
    for package in package_list[index]:
       if package.package_id == package_id:
          return package
    return None

def remove(package_id):
    index = hash_function(package_id)
    for package in package_list[index]:
       if package.package_id == package_id:
          package_list[index].remove(package)
          return "Item has been deleted"
    return "Package doesn't exist"
       