import dlt
from dlt.sources.rest_api import rest_api_source # helps to import all REST API sources



def lower_email(record):
    record['email'] = record['email'].lower()
    return record

# define ou restapi source

source = rest_api_source({
    'client':{
        'base_url': 'https://jsonplaceholder.typicode.com/'
    },
    'resources':[{
        "name": "users",
        "processing_steps":[
            {"filter": lambda x: x['id'] %2 != 0}, # 1,3,5,7,9
            {"map": lower_email} # function to lower email addresses
        ]
        ,
        },
        "posts"
    ]
})




    
    
    #pipeline object definition
    
pipeline = dlt.pipeline(
      pipeline_name="jsonplaceholder_pipeline",
      destination="duckdb",   
    )
    
    
    
    
if __name__ == "__main__":
    pipeline.run(source)   
    
    with pipeline.sql_client() as con:    # add primary key manually
        con.execute("ALTER TABLE jsonplaceholder_pipeline_dataset.users ADD CONSTRAINT users_pk PRIMARY KEY (id);")
        con.execute("ALTER TABLE jsonplaceholder_pipeline_dataset.posts ADD CONSTRAINT posts_pk PRIMARY KEY (id);")
