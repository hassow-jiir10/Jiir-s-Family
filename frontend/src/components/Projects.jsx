import React, { useState } from 'react';
import { Briefcase, Filter } from 'lucide-react';
import { Card, CardContent } from './ui/card';
import { Button } from './ui/button';
import { projectsData } from '../mock';

export const Projects = () => {
  const [filter, setFilter] = useState('All');

  const filteredProjects = filter === 'All'
    ? projectsData
    : projectsData.filter(project => project.category === filter);

  return (
    <section id="projects" className="py-24 bg-gradient-to-b from-gray-50 to-white">
      <div className="container mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <div className="max-w-3xl mx-auto text-center mb-12">
          <div className="inline-flex items-center gap-2 bg-amber-100 rounded-full px-4 py-2 mb-4">
            <Briefcase className="w-4 h-4 text-amber-600" />
            <span className="text-amber-800 text-sm font-semibold">Our Portfolio</span>
          </div>
          <h2 className="text-4xl md:text-5xl font-bold text-gray-900 mb-6">
            Featured Projects
          </h2>
          <p className="text-lg text-gray-600">
            Explore our portfolio of successful residential and commercial construction projects.
          </p>
        </div>

        {/* Filter Buttons */}
        <div className="flex flex-wrap justify-center gap-4 mb-12">
          <Button
            onClick={() => setFilter('All')}
            variant={filter === 'All' ? 'default' : 'outline'}
            className={`${
              filter === 'All'
                ? 'bg-amber-600 hover:bg-amber-700 text-white'
                : 'border-2 border-gray-300 text-gray-700 hover:border-amber-600 hover:text-amber-600'
            } transition-all duration-300`}
          >
            <Filter className="w-4 h-4 mr-2" />
            All Projects
          </Button>
          <Button
            onClick={() => setFilter('Residential')}
            variant={filter === 'Residential' ? 'default' : 'outline'}
            className={`${
              filter === 'Residential'
                ? 'bg-amber-600 hover:bg-amber-700 text-white'
                : 'border-2 border-gray-300 text-gray-700 hover:border-amber-600 hover:text-amber-600'
            } transition-all duration-300`}
          >
            Residential
          </Button>
          <Button
            onClick={() => setFilter('Commercial')}
            variant={filter === 'Commercial' ? 'default' : 'outline'}
            className={`${
              filter === 'Commercial'
                ? 'bg-amber-600 hover:bg-amber-700 text-white'
                : 'border-2 border-gray-300 text-gray-700 hover:border-amber-600 hover:text-amber-600'
            } transition-all duration-300`}
          >
            Commercial
          </Button>
        </div>

        {/* Projects Grid */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {filteredProjects.map((project) => (
            <Card
              key={project.id}
              className="group overflow-hidden border-2 border-gray-100 hover:border-amber-200 transition-all duration-500 hover:shadow-2xl hover:-translate-y-2"
            >
              {/* Project Image */}
              <div className="relative h-64 overflow-hidden">
                <img
                  src={project.image}
                  alt={project.title}
                  className="w-full h-full object-cover transition-transform duration-700 group-hover:scale-110"
                />
                <div className="absolute inset-0 bg-gradient-to-t from-slate-900/80 via-slate-900/20 to-transparent opacity-0 group-hover:opacity-100 transition-opacity duration-500"></div>
                
                {/* Category Badge */}
                <div className="absolute top-4 right-4">
                  <span className={`px-3 py-1 rounded-full text-xs font-semibold backdrop-blur-sm ${
                    project.category === 'Residential'
                      ? 'bg-blue-500/90 text-white'
                      : 'bg-purple-500/90 text-white'
                  }`}>
                    {project.category}
                  </span>
                </div>
              </div>

              <CardContent className="p-6">
                <h3 className="text-xl font-bold text-gray-900 mb-2 group-hover:text-amber-600 transition-colors duration-300">
                  {project.title}
                </h3>
                <p className="text-gray-600 mb-4">{project.description}</p>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-gray-500 font-medium">Completed: {project.completedYear}</span>
                </div>
              </CardContent>
            </Card>
          ))}
        </div>
      </div>
    </section>
  );
};